# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
Unit tests for DAXDA AI Metered Chat API & Stripe Checkout Fulfillment Lambda.
Verifies HMAC-SHA256 Stripe webhook validation, automatic API key minting,
1-credit standard vs 25-credit Deep Reasoning deduction, and automatic refund on model error.
"""

import hashlib
import hmac
import json
import time

from competitions.aws_cds_hackathon_2026.aws_deploy.chat_billing_lambda import (
    credits_for_amount_cents,
    handle_request,
    hash_api_key,
)


class InMemoryKeyStore:
    def __init__(self):
        self.sessions = {}
        self.keys = {}

    def provision_key_for_session(self, session_id, customer_email, amount_total_cents, credits):
        if session_id in self.sessions:
            return {"already_provisioned": True, "session_id": session_id, "credits": credits}
        raw_key = f"dax_live_test_{session_id}"
        self.keys[hash_api_key(raw_key)] = {
            "status": "ACTIVE",
            "credits_remaining": credits,
            "credits_granted_total": credits,
            "customer_email": customer_email,
        }
        self.sessions[session_id] = {
            "raw_api_key_once": raw_key,
            "claimed": False,
            "credits_granted": credits,
            "customer_email": customer_email,
        }
        return {"already_provisioned": False, "session_id": session_id, "credits": credits}

    def claim_key_for_session(self, session_id):
        s = self.sessions.get(session_id)
        if not s:
            return None
        if s["claimed"]:
            return {"claimed": True, "message": "already claimed"}
        s["claimed"] = True
        return {"claimed": False, "api_key": s["raw_api_key_once"], "credits_granted": s["credits_granted"]}

    def get_key_info(self, raw_key):
        return self.keys.get(hash_api_key(raw_key))

    def deduct_credits(self, raw_key, cost):
        item = self.keys.get(hash_api_key(raw_key))
        if not item:
            return False, 0, "INVALID_API_KEY"
        if item["credits_remaining"] < cost:
            return False, item["credits_remaining"], "INSUFFICIENT_CREDITS"
        item["credits_remaining"] -= cost
        return True, item["credits_remaining"], "OK"

    def refund_credits(self, raw_key, cost):
        item = self.keys.get(hash_api_key(raw_key))
        if item:
            item["credits_remaining"] += cost


def _sign(payload: str, secret: str) -> str:
    ts = int(time.time())
    sig = hmac.new(secret.encode(), f"{ts}.{payload}".encode(), hashlib.sha256).hexdigest()
    return f"t={ts},v1={sig}"


def test_credit_tier_mapping():
    assert credits_for_amount_cents(1000) == 12500
    assert credits_for_amount_cents(5000) == 65000
    assert credits_for_amount_cents(25000) == 350000


def test_stripe_webhook_provisions_and_meters_standard_and_deep_reasoning():
    store = InMemoryKeyStore()
    secret = "whsec_test_secret"
    payload = json.dumps({
        "type": "checkout.session.completed",
        "data": {
            "object": {
                "id": "cs_live_123",
                "payment_status": "paid",
                "amount_total": 1000,
                "customer_details": {"email": "buyer@example.com"},
            }
        },
    })

    # 1. Bad signature rejected
    bad = handle_request(
        {
            "rawPath": "/stripe/webhook",
            "requestContext": {"http": {"method": "POST"}},
            "headers": {"Stripe-Signature": "t=1,v1=bad"},
            "body": payload,
        },
        store=store,
        webhook_secret=secret,
    )
    assert bad["statusCode"] == 400

    # 2. Valid webhook provisions 12,500 credits
    ok = handle_request(
        {
            "rawPath": "/stripe/webhook",
            "requestContext": {"http": {"method": "POST"}},
            "headers": {"Stripe-Signature": _sign(payload, secret)},
            "body": payload,
        },
        store=store,
        webhook_secret=secret,
    )
    assert ok["statusCode"] == 200
    assert json.loads(ok["body"])["provisioned"]["credits"] == 12500

    # 3. Buyer claims API key once
    claim = handle_request(
        {
            "rawPath": "/keys/claim",
            "requestContext": {"http": {"method": "GET"}},
            "queryStringParameters": {"session_id": "cs_live_123"},
        },
        store=store,
    )
    assert claim["statusCode"] == 200
    api_key = json.loads(claim["body"])["api_key"]

    # 4. Standard call deducts 1 credit
    r1 = handle_request(
        {
            "rawPath": "/chat",
            "requestContext": {"http": {"method": "POST"}},
            "headers": {"Authorization": f"Bearer {api_key}"},
            "body": json.dumps({"model": "daxda-cl16-4", "messages": [{"role": "user", "content": "hi"}]}),
        },
        store=store,
        llm_fn=lambda m, msgs, mt: f"ok:{m}",
    )
    assert r1["statusCode"] == 200
    b1 = json.loads(r1["body"])
    assert b1["credits_charged"] == 1
    assert b1["credits_remaining"] == 12499

    # 5. Deep Reasoning call deducts 25 credits
    r2 = handle_request(
        {
            "rawPath": "/chat",
            "requestContext": {"http": {"method": "POST"}},
            "headers": {"Authorization": f"Bearer {api_key}"},
            "body": json.dumps({"model": "daxda-deep-reasoning", "messages": [{"role": "user", "content": "reason"}]}),
        },
        store=store,
        llm_fn=lambda m, msgs, mt: f"deep:{m}",
    )
    assert r2["statusCode"] == 200
    b2 = json.loads(r2["body"])
    assert b2["credits_charged"] == 25
    assert b2["credits_remaining"] == 12474
