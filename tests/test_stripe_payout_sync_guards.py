# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial

"""
Unit tests for DaxdaStripeDockerBridge fail-closed ledger solvency guards,
environment destination precedence, CAGE/UEI validation, and Stripe API routing
(stripe.Payout.create vs stripe.Transfer.create vs stripe.treasury.OutboundTransfer.create).
"""

from types import SimpleNamespace
import pytest

from daxda_guard.metered_billing import MeteredBillingEngine
import tools.daxda_stripe_payout_sync as payout_mod
from tools.daxda_stripe_payout_sync import DaxdaStripeDockerBridge


def _make_funded_engine(tmp_path, balance_usd: float = 200.0) -> MeteredBillingEngine:
    db_path = str(tmp_path / "ledger.db")
    engine = MeteredBillingEngine(db_path=db_path)
    now_iso = "2026-12-14T00:00:00Z"
    with engine._get_connection() as conn:
        conn.execute(
            """
            INSERT OR REPLACE INTO tenants (
                tenant_id, customer_name, customer_email, company_name,
                credit_balance_usd, tier, status, created_at_utc, updated_at_utc
            ) VALUES (
                'tenant-daxda-treasury', 'Nicole Bess', 'nicole@daxda.ia',
                'DAXDA AI LLC', ?, 'FOUNDER_TREASURY', 'ACTIVE', ?, ?
            );
            """,
            (balance_usd, now_iso, now_iso),
        )
    return engine


def test_rejects_payout_exceeding_local_sqlite_ledger_balance(tmp_path):
    engine = _make_funded_engine(tmp_path, balance_usd=50.0)
    cfg_path = str(tmp_path / "cfg.json")
    bridge = DaxdaStripeDockerBridge(billing_engine=engine, config_path=cfg_path)

    res = bridge.execute_payout(amount_usd=75.0, target="stripe")
    assert res["status"] == "REJECTED_INSUFFICIENT_LEDGER_FUNDS"
    assert res["error_code"] == "INSUFFICIENT_LEDGER_BALANCE"
    assert res["available_ledger_usd"] == 50.0
    assert res["requested_payout_usd"] == 75.0


def test_federal_partner_rejects_pending_or_invalid_cage_uei(tmp_path, monkeypatch):
    monkeypatch.delenv("STANDING_AMERICAN_MILESTONE_CAGE", raising=False)
    monkeypatch.delenv("STANDING_AMERICAN_MILESTONE_UEI", raising=False)
    engine = _make_funded_engine(tmp_path, balance_usd=100.0)
    cfg_path = str(tmp_path / "missing_cfg.json")
    bridge = DaxdaStripeDockerBridge(billing_engine=engine, config_path=cfg_path)

    res = bridge.execute_payout(amount_usd=25.0, target="federal_partner")
    assert res["status"] == "ERROR"
    assert res["error_code"] == "INVALID_FEDERAL_PARTNER_IDENTIFIERS"


def test_env_destination_overrides_stale_sqlite_fa_and_calls_stripe_payout(tmp_path, monkeypatch):
    engine = _make_funded_engine(tmp_path, balance_usd=200.0)
    # Seed a stale fa_ row as default in SQLite
    engine.link_payout_destination(
        tenant_id="tenant-daxda-treasury",
        owner_name="Nicole Bess",
        destination_type="STRIPE_FINANCIAL_ACCOUNT",
        account_identifier="fa_stale_placeholder_12345",
        network_or_platform="Stripe Treasury",
        settlement_currency="USD",
        is_default=1,
    )
    monkeypatch.setenv("STRIPE_PAYOUT_DESTINATION_ID", "ba_1RealBankAccount")

    bridge = DaxdaStripeDockerBridge(billing_engine=engine, config_path=str(tmp_path / "cfg.json"))
    bridge.api_key = "sk_test_dummy"
    monkeypatch.setattr(
        bridge,
        "query_live_stripe_balance",
        lambda max_age_sec=0.0: {"verified": True, "livemode": False, "available_usd": 500.0, "pending_usd": 0.0},
    )
    monkeypatch.setattr(
        bridge,
        "query_live_stripe_account",
        lambda max_age_sec=0.0: {"verified": True, "account_id": "acct_own123", "payouts_enabled": True},
    )

    called = {}

    def fake_payout_create(**kwargs):
        called.update(kwargs)
        return SimpleNamespace(id="po_verified_12345")

    monkeypatch.setattr(payout_mod.stripe.Payout, "create", fake_payout_create)

    res = bridge.execute_payout(amount_usd=120.0, target="stripe")
    assert res["status"] == "SETTLEMENT_DISPATCHED"
    assert res["target_type"] == "STRIPE_EXTERNAL_ACCOUNT"
    assert res["provider_ref"] == "po_verified_12345"
    assert res["remaining_treasury_balance_usd"] == 80.0
    assert called["amount"] == 12000
    assert called["destination"] == "ba_1RealBankAccount"


def test_unverified_fa_fails_closed_when_treasury_not_onboarded(tmp_path, monkeypatch):
    monkeypatch.delenv("STRIPE_PAYOUT_DESTINATION_ID", raising=False)
    monkeypatch.delenv("STRIPE_TREASURY_FINANCIAL_ACCOUNT_ID", raising=False)
    engine = _make_funded_engine(tmp_path, balance_usd=100.0)
    engine.link_payout_destination(
        tenant_id="tenant-daxda-treasury",
        owner_name="Nicole Bess",
        destination_type="STRIPE_FINANCIAL_ACCOUNT",
        account_identifier="fa_unverified_legacy_id",
        network_or_platform="Stripe Treasury",
        settlement_currency="USD",
        is_default=1,
    )

    bridge = DaxdaStripeDockerBridge(billing_engine=engine, config_path=str(tmp_path / "cfg.json"))
    bridge.api_key = "sk_test_dummy"
    monkeypatch.setattr(
        bridge,
        "query_live_stripe_balance",
        lambda max_age_sec=0.0: {"verified": True, "livemode": False, "available_usd": 500.0, "pending_usd": 0.0},
    )
    monkeypatch.setattr(
        bridge,
        "query_live_stripe_account",
        lambda max_age_sec=0.0: {"verified": True, "account_id": "acct_own123", "payouts_enabled": True},
    )
    monkeypatch.setattr(
        bridge,
        "query_live_stripe_treasury",
        lambda max_age_sec=0.0: {"onboarded": False, "financial_accounts": [], "status": "TREASURY_NOT_ONBOARDED"},
    )

    res = bridge.execute_payout(amount_usd=50.0, target="stripe")
    assert res["status"] == "ERROR"
    assert res["error_code"] == "STRIPE_TREASURY_NOT_ONBOARDED"

    # Ledger balance must remain untouched at $100.00
    with engine._get_connection() as conn:
        bal = conn.execute(
            "SELECT credit_balance_usd FROM tenants WHERE tenant_id = 'tenant-daxda-treasury';"
        ).fetchone()["credit_balance_usd"]
    assert bal == 100.0
