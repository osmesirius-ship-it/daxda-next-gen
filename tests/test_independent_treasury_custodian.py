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
