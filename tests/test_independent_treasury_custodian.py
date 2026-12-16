# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
Tests for DAXDA Independent Treasury Custodian Ledger & Separation of Authority.
Verifies that:
  1. AI operator proposals never mutate settled balances.
  2. Human custodian approval requires external settlement ref & sufficient verified USD.
  3. Approved entries form a tamper-evident SHA-256 hash chain.
  4. Direct tampering with settled entries is detected by verify_chain().
"""

import sqlite3
import pytest

from tools.daxda_treasury_custodian import IndependentTreasuryCustodian


def test_operator_proposal_does_not_mutate_balances(tmp_path):
    db = str(tmp_path / "custodian.db")
    custodian = IndependentTreasuryCustodian(db_path=db)

    prop = custodian.submit_proposal(
        submitted_by_operator="Dexter (DAXDA AI Operator)",
        proposal_type="DEPIN_EPOCH_SWEEP_SETTLEMENT",
        target_account_id="tenant-hardware-expansion-pool",
        proposed_amount_usd=250.00,
        merkle_proof_root="a" * 64,
        metadata={"epoch_number": 6},
    )
    assert prop["status"] == "PENDING_CUSTODIAN_APPROVAL"

    status = custodian.get_status()
    assert len(status["pending_proposals"]) == 1
    balances = {a["account_id"]: a["settled_balance_usd"] for a in status["accounts"]}
    assert balances["tenant-hardware-expansion-pool"] == 0.0
    assert balances["tenant-daxda-treasury"] == 0.0


def test_custodian_approval_and_hash_chain_integrity(tmp_path):
    db = str(tmp_path / "custodian.db")
    custodian = IndependentTreasuryCustodian(db_path=db)

    p1 = custodian.submit_proposal(
        submitted_by_operator="Dexter",
        proposal_type="DEPIN_EPOCH_SWEEP_SETTLEMENT",
        target_account_id="tenant-hardware-expansion-pool",
        proposed_amount_usd=125.50,
        merkle_proof_root="b" * 64,
    )
    res1 = custodian.approve_proposal(
        proposal_id=p1["proposal_id"],
        custodian_name="Nicole Bess",
        external_settlement_ref="stripe_tr_001",
        verified_external_usd=125.50,
    )
    assert res1["status"] == "APPROVED_AND_SETTLED"

    p2 = custodian.submit_proposal(
        submitted_by_operator="Dexter",
        proposal_type="DEPIN_EPOCH_SWEEP_SETTLEMENT",
        target_account_id="tenant-daxda-treasury",
        proposed_amount_usd=300.00,
        merkle_proof_root="c" * 64,
    )
    res2 = custodian.approve_proposal(
        proposal_id=p2["proposal_id"],
        custodian_name="Nicole Bess",
        external_settlement_ref="stripe_tr_002",
        verified_external_usd=500.00,
    )
    assert res2["prev_hash"] == res1["entry_hash"]

    chain = custodian.verify_chain()
    assert chain["valid"] is True
    assert chain["entries_checked"] == 2
    assert chain["head_hash"] == res2["entry_hash"]

    balances = {a["account_id"]: a["settled_balance_usd"] for a in custodian.get_status()["accounts"]}
    assert balances["tenant-hardware-expansion-pool"] == 125.50
    assert balances["tenant-daxda-treasury"] == 300.00


def test_custodian_fail_closed_validation_and_tamper_detection(tmp_path):
    db = str(tmp_path / "custodian.db")
    custodian = IndependentTreasuryCustodian(db_path=db)

    p = custodian.submit_proposal(
        submitted_by_operator="Dexter",
        proposal_type="DEPIN_EPOCH_SWEEP_SETTLEMENT",
        target_account_id="tenant-hardware-expansion-pool",
        proposed_amount_usd=100.00,
        merkle_proof_root="d" * 64,
    )

    # Insufficient external verified funds must fail closed
    with pytest.raises(ValueError, match="Insufficient verified external funds"):
        custodian.approve_proposal(
            proposal_id=p["proposal_id"],
            custodian_name="Nicole Bess",
            external_settlement_ref="stripe_tr_003",
            verified_external_usd=50.00,
        )

    # Missing custodian name must fail closed
    with pytest.raises(ValueError, match="custodian_name"):
        custodian.approve_proposal(
            proposal_id=p["proposal_id"],
            custodian_name="",
            external_settlement_ref="stripe_tr_003",
            verified_external_usd=100.00,
        )

    # Approve legitimately, then verify tamper detection
    custodian.approve_proposal(
        proposal_id=p["proposal_id"],
        custodian_name="Nicole Bess",
        external_settlement_ref="stripe_tr_003",
        verified_external_usd=100.00,
    )
    assert custodian.verify_chain()["valid"] is True

    # Simulate unauthorized direct DB modification
    with sqlite3.connect(db) as conn:
        conn.execute("UPDATE custodian_ledger_entries SET amount_usd = 999999.0 WHERE seq = 1;")

    tampered = custodian.verify_chain()
    assert tampered["valid"] is False
    assert "Tamper detected" in tampered["error"]


def test_ubi_closed_five_equation_distribution_and_dust_conservation(tmp_path):
    db = str(tmp_path / "custodian_ubi.db")
    custodian = IndependentTreasuryCustodian(db_path=db)

    # Enroll 3 unique recipients; duplicate identity proof must fail (Sybil resistance)
    for idx in range(1, 4):
        custodian.register_ubi_recipient(
            recipient_id=f"citizen-{idx}",
            identity_proof_hash=f"id_hash_{idx}",
            custodian_name="Nicole Bess",
        )
    with pytest.raises(sqlite3.IntegrityError):
        custodian.register_ubi_recipient(
            recipient_id="citizen-sybil",
            identity_proof_hash="id_hash_1",
            custodian_name="Nicole Bess",
        )

    # Propose $100.00 epoch: ops=$25, hw=$15, stab=$10, gross_ubi=$50 -> 3 recipients => $16.66 each ($49.98) + $0.02 dust to reserve
    ep = custodian.propose_ubi_epoch_distribution(
        submitted_by_operator="Dexter (DAXDA AI Operator)",
        verified_revenue_usd=100.00,
    )
    assert ep["status"] == "PENDING_CUSTODIAN_APPROVAL"
    assert ep["shortfall_mode"] == "NORMAL_SURPLUS"
    assert ep["ops_allocation_usd"] == 25.00
    assert ep["hardware_allocation_usd"] == 15.00
    assert ep["per_recipient_payout_usd"] == 16.66
    assert ep["distributable_ubi_usd"] == 49.98
    assert ep["rounding_dust_usd"] == 0.02
    assert ep["net_stabilization_delta_usd"] == 10.02

    # Proposal-only: balances must still be $0.00
    balances_before = {a["account_id"]: a["settled_balance_usd"] for a in custodian.get_status()["accounts"]}
    assert all(v == 0.0 for v in balances_before.values())

    # Single custodian or AI operator must fail closed (quorum is 2 human custodians)
    with pytest.raises(ValueError, match="quorum"):
        custodian.approve_ubi_epoch_distribution(
            epoch_id=ep["epoch_id"],
            custodian_names=["Nicole Bess"],
            external_settlement_ref="stripe_ubi_001",
            verified_external_usd=100.00,
        )
    with pytest.raises(ValueError, match="AI operator"):
        custodian.approve_ubi_epoch_distribution(
            epoch_id=ep["epoch_id"],
            custodian_names=["Nicole Bess", "Dexter (DAXDA AI Operator)"],
            external_settlement_ref="stripe_ubi_001",
            verified_external_usd=100.00,
        )

    # Approve with 2 distinct human custodians
    settled = custodian.approve_ubi_epoch_distribution(
        epoch_id=ep["epoch_id"],
        custodian_names=["Nicole Bess", "Independent Trustee A"],
        external_settlement_ref="stripe_ubi_001",
        verified_external_usd=100.00,
    )
    assert settled["status"] == "APPROVED_AND_SETTLED"
    assert custodian.verify_chain()["valid"] is True

    balances = {a["account_id"]: a["settled_balance_usd"] for a in custodian.get_status()["accounts"]}
    assert balances["tenant-daxda-treasury"] == 25.00
    assert balances["tenant-hardware-expansion-pool"] == 15.00
    assert balances["tenant-ubi-stabilization-reserve"] == 10.02
    assert balances["tenant-ubi-citizen-dividend-pool"] == 49.98
    # Exact cent conservation: 25 + 15 + 10.02 + 49.98 == 100.00
    assert round(sum(balances.values()), 2) == 100.00


def test_ubi_shortfall_drawdown_inflation_floor_and_policy_governance(tmp_path):
    db = str(tmp_path / "custodian_ubi_shortfall.db")
    custodian = IndependentTreasuryCustodian(db_path=db)

    for idx in range(1, 3):
        custodian.register_ubi_recipient(
            recipient_id=f"citizen-{idx}",
            identity_proof_hash=f"proof_{idx}",
            custodian_name="Nicole Bess",
        )

    # Epoch 1: build stabilization reserve ($100 rev -> $10 reserve)
    ep1 = custodian.propose_ubi_epoch_distribution("Dexter", verified_revenue_usd=100.00)
    custodian.approve_ubi_epoch_distribution(
        ep1["epoch_id"],
        custodian_names=["Nicole Bess", "Trustee B"],
        external_settlement_ref="eft_001",
        verified_external_usd=100.00,
    )

    # Epoch 2: revenue shortfall ($20 rev -> gross_ubi=$10) with 10% inflation (CPI=1.10 -> floor=$11/person = $22 total)
    # Deficit is $12, but reserve only has $10 -> draw down $10, scale pro-rata ($20 / 2 = $10/person), zero debt!
    ep2 = custodian.propose_ubi_epoch_distribution("Dexter", verified_revenue_usd=20.00, cpi_ratio=1.10)
    assert ep2["inflation_adjusted_floor_usd"] == 11.00
    assert ep2["stabilization_drawdown_usd"] == 10.00
    assert ep2["shortfall_mode"] == "PRO_RATA_SOLVENCY_SCALED"
    assert ep2["per_recipient_payout_usd"] == 10.00
    assert ep2["distributable_ubi_usd"] == 20.00
    # Reserve inflow is $2.00 (10% of $20) minus $10.00 drawdown = -$8.00 net delta -> reserve ends at $2.00
    assert ep2["net_stabilization_delta_usd"] == -8.00

    custodian.approve_ubi_epoch_distribution(
        ep2["epoch_id"],
        custodian_names=["Nicole Bess", "Trustee B"],
        external_settlement_ref="eft_002",
        verified_external_usd=20.00,
    )
    balances = {a["account_id"]: a["settled_balance_usd"] for a in custodian.get_status()["accounts"]}
    assert balances["tenant-ubi-stabilization-reserve"] == 2.00
    assert custodian.verify_chain()["valid"] is True

    # Policy update: AI operator blocked, invalid weight sum blocked, valid 2-custodian update succeeds
    with pytest.raises(ValueError, match="AI operator"):
        custodian.update_ubi_policy(
            ["Nicole Bess", "Dexter"],
            alpha_ops=0.20, alpha_hardware=0.10, alpha_stabilization=0.10, alpha_ubi=0.60,
        )
    with pytest.raises(ValueError, match="sum to 1.0"):
        custodian.update_ubi_policy(
            ["Nicole Bess", "Trustee B"],
            alpha_ops=0.50, alpha_hardware=0.50, alpha_stabilization=0.10, alpha_ubi=0.10,
        )
    updated = custodian.update_ubi_policy(
        ["Nicole Bess", "Trustee B"],
        alpha_ops=0.20, alpha_hardware=0.10, alpha_stabilization=0.10, alpha_ubi=0.60,
        base_floor_usd=15.00, cpi_ratio=1.05,
    )
    assert updated["alpha_ubi"] == 0.60
    assert updated["base_floor_usd"] == 15.00
    assert updated["cpi_ratio"] == 1.05

