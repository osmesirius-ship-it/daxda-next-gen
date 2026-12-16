#!/usr/bin/env python3
# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA AI — Metered Chat API & Stripe Checkout Fulfillment Lambda (us-east-1)
============================================================================
Single-file, zero-external-dependency (stdlib + boto3) AWS Lambda Function URL handler:

Routes:
  - GET  /health                  -> Health & pricing metadata
  - POST /stripe/webhook          -> Verifies Stripe-Signature (HMAC-SHA256), handles
                                     checkout.session.completed, mints DAXDA API key
                                     (dax_live_...) and credits DynamoDB table.
  - GET  /keys/claim?session_id=  -> One-time claim of newly minted API key after Stripe Checkout.
  - GET  /credits                 -> Returns remaining credits for Bearer API key.
  - POST /chat                    -> Validates Bearer API key, atomically deducts 1 credit
                                     (standard/audit) or 25 credits (deep reasoning),
                                     invokes Amazon Bedrock Converse API in us-east-1,
                                     and returns reply + remaining credits + Merkle receipt.
"""

from __future__ import annotations

import hashlib
import hmac
import json
import os
import secrets
import time
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Tuple

try:
    import boto3
    from botocore.exceptions import ClientError
except ImportError:  # pragma: no cover - local test fallback
    boto3 = None
    ClientError = Exception

AWS_REGION = os.environ.get("AWS_REGION", "us-east-1")
DDB_TABLE_NAME = os.environ.get("DAXDA_KEYS_TABLE", "daxda_api_keys")
STRIPE_WEBHOOK_SECRET = os.environ.get("STRIPE_WEBHOOK_SECRET", "")
ALLOWED_ORIGIN = os.environ.get("ALLOWED_ORIGIN", "https://daxda-next-gen.amplify.app")

STANDARD_MODEL_ID = os.environ.get("BEDROCK_STANDARD_MODEL_ID", "us.amazon.nova-lite-v1:0")
DEEP_MODEL_ID = os.environ.get("BEDROCK_DEEP_MODEL_ID", "us.amazon.nova-pro-v1:0")

MODEL_CONFIG: Dict[str, Dict[str, Any]] = {
    "daxda-cl16-4": {"credits": 1, "model_id": STANDARD_MODEL_ID, "max_tokens": 1024},
    "daxda-audit": {"credits": 1, "model_id": STANDARD_MODEL_ID, "max_tokens": 1024},
    "daxda-deep-reasoning": {"credits": 25, "model_id": DEEP_MODEL_ID, "max_tokens": 2048},
}

SYSTEM_PROMPT = (
    "You are DAXDA AI, a concise, mathematically grounded engineering and reasoning assistant "
    "operating under the Nicole Protocol Cl(16,4) fail-closed containment architecture. "
    "Be direct, accurate, and helpful. Never fabricate tool outputs, credentials, or verified facts."
)


def _cors_headers(origin: Optional[str] = None) -> Dict[str, str]:
    allow = ALLOWED_ORIGIN
    if origin and (origin == ALLOWED_ORIGIN or origin.startswith("http://localhost:") or origin.startswith("http://127.0.0.1:")):
        allow = origin
    return {
        "Content-Type": "application/json",
        "Access-Control-Allow-Origin": allow,
        "Access-Control-Allow-Headers": "Content-Type, Authorization, Stripe-Signature",
        "Access-Control-Allow-Methods": "GET, POST, OPTIONS",
    }


def _response(status: int, body: Dict[str, Any], origin: Optional[str] = None) -> Dict[str, Any]:
    return {
        "statusCode": status,
        "headers": _cors_headers(origin),
        "body": json.dumps(body),
    }


def hash_api_key(raw_key: str) -> str:
    return hashlib.sha256(raw_key.encode("utf-8")).hexdigest()


def credits_for_amount_cents(amount_total_cents: int) -> int:
    """Maps Stripe checkout amount_total (in cents) to DAXDA compute credits."""
    if amount_total_cents >= 25000:
        return 350000  # $250/wk Dedicated Xeon tier credit allocation
    if amount_total_cents >= 5000:
        return 65000   # $50 Pro Pack (+4% bonus)
    if amount_total_cents >= 1000:
        return 12500   # $10 Starter Pack
    return max(0, int((amount_total_cents / 100.0) / 0.0008))


def verify_stripe_signature(payload_bytes: bytes, sig_header: str, secret: str, tolerance_sec: int = 300) -> bool:
    """Verifies Stripe-Signature header using HMAC-SHA256 (t=...,v1=...)."""
    if not secret or not sig_header:
        return False
    parts: Dict[str, List[str]] = {}
    for item in sig_header.split(","):
        if "=" in item:
            k, v = item.split("=", 1)
            parts.setdefault(k.strip(), []).append(v.strip())
    timestamps = parts.get("t", [])
    v1_sigs = parts.get("v1", [])
    if not timestamps or not v1_sigs:
        return False
    try:
        ts = int(timestamps[0])
    except ValueError:
        return False
    if abs(int(time.time()) - ts) > tolerance_sec:
        return False
    signed_payload = f"{ts}.".encode("utf-8") + payload_bytes
    expected = hmac.new(secret.encode("utf-8"), signed_payload, hashlib.sha256).hexdigest()
    return any(hmac.compare_digest(expected, sig) for sig in v1_sigs)


class DynamoKeyStore:
    """DynamoDB-backed API key & credit ledger with atomic conditional deduction."""

    def __init__(self, table_name: str = DDB_TABLE_NAME, region: str = AWS_REGION):
        self.ddb = boto3.resource("dynamodb", region_name=region)
        self.table = self.ddb.Table(table_name)

    def provision_key_for_session(
        self,
        session_id: str,
        customer_email: str,
        amount_total_cents: int,
        credits: int,
    ) -> Dict[str, Any]:
        """Idempotently mints an API key for a completed Stripe Checkout session."""
        session_pk = f"SESSION#{session_id}"
        existing = self.table.get_item(Key={"pk": session_pk}).get("Item")
        if existing:
            return {
                "already_provisioned": True,
                "session_id": session_id,
                "credits": int(existing.get("credits_granted", credits)),
            }

        raw_key = f"dax_live_{secrets.token_urlsafe(24)}"
        key_hash = hash_api_key(raw_key)
        now_iso = datetime.now(timezone.utc).isoformat()

        self.table.put_item(
            Item={
                "pk": f"KEY#{key_hash}",
                "record_type": "API_KEY",
                "customer_email": customer_email or "unknown",
                "credits_remaining": int(credits),
                "credits_granted_total": int(credits),
                "amount_paid_cents": int(amount_total_cents),
                "stripe_session_id": session_id,
                "status": "ACTIVE",
                "created_at_utc": now_iso,
                "updated_at_utc": now_iso,
            }
        )
        self.table.put_item(
            Item={
                "pk": session_pk,
                "record_type": "CHECKOUT_SESSION",
                "raw_api_key_once": raw_key,
                "claimed": False,
                "customer_email": customer_email or "unknown",
                "credits_granted": int(credits),
                "amount_paid_cents": int(amount_total_cents),
                "created_at_utc": now_iso,
            }
        )
        return {
            "already_provisioned": False,
            "session_id": session_id,
            "credits": int(credits),
            "key_prefix": raw_key[:14] + "...",
        }

    def claim_key_for_session(self, session_id: str) -> Optional[Dict[str, Any]]:
        """Allows the buyer to claim their newly minted API key once after checkout."""
        session_pk = f"SESSION#{session_id}"
        item = self.table.get_item(Key={"pk": session_pk}).get("Item")
        if not item:
            return None
        if item.get("claimed"):
            return {"claimed": True, "message": "API key for this checkout session was already claimed."}
        self.table.update_item(
            Key={"pk": session_pk},
            UpdateExpression="SET claimed = :t, raw_api_key_once = :redacted",
            ExpressionAttributeValues={":t": True, ":redacted": "CLAIMED"},
        )
        return {
            "claimed": False,
            "api_key": item["raw_api_key_once"],
            "credits_granted": int(item["credits_granted"]),
            "customer_email": item.get("customer_email", ""),
        }

    def get_key_info(self, raw_key: str) -> Optional[Dict[str, Any]]:
        item = self.table.get_item(Key={"pk": f"KEY#{hash_api_key(raw_key)}"}).get("Item")
        if not item:
            return None
        return {
            "status": item.get("status", "ACTIVE"),
            "credits_remaining": int(item.get("credits_remaining", 0)),
            "credits_granted_total": int(item.get("credits_granted_total", 0)),
            "customer_email": item.get("customer_email", ""),
        }

    def deduct_credits(self, raw_key: str, cost: int) -> Tuple[bool, int, str]:
        """Atomically deducts `cost` credits if key is ACTIVE and balance >= cost."""
        now_iso = datetime.now(timezone.utc).isoformat()
        try:
            resp = self.table.update_item(
                Key={"pk": f"KEY#{hash_api_key(raw_key)}"},
                UpdateExpression="SET credits_remaining = credits_remaining - :c, updated_at_utc = :now",
                ConditionExpression="#st = :active AND credits_remaining >= :c",
                ExpressionAttributeNames={"#st": "status"},
                ExpressionAttributeValues={":c": int(cost), ":active": "ACTIVE", ":now": now_iso},
                ReturnValues="UPDATED_NEW",
            )
            remaining = int(resp["Attributes"]["credits_remaining"])
            return True, remaining, "OK"
        except ClientError as e:
            code = getattr(e, "response", {}).get("Error", {}).get("Code", "")
            if code == "ConditionalCheckFailedException":
                info = self.get_key_info(raw_key)
                if not info:
                    return False, 0, "INVALID_API_KEY"
                if info["status"] != "ACTIVE":
                    return False, info["credits_remaining"], "KEY_SUSPENDED"
                return False, info["credits_remaining"], "INSUFFICIENT_CREDITS"
            raise

    def refund_credits(self, raw_key: str, cost: int) -> None:
        now_iso = datetime.now(timezone.utc).isoformat()
        self.table.update_item(
            Key={"pk": f"KEY#{hash_api_key(raw_key)}"},
            UpdateExpression="SET credits_remaining = credits_remaining + :c, updated_at_utc = :now",
            ExpressionAttributeValues={":c": int(cost), ":now": now_iso},
        )


def invoke_bedrock_chat(model_id: str, messages: List[Dict[str, str]], max_tokens: int = 1024) -> str:
    """Calls Amazon Bedrock Converse API in us-east-1."""
    client = boto3.client("bedrock-runtime", region_name=AWS_REGION)
    bedrock_msgs = []
    for m in messages[-12:]:
        role = m.get("role", "user")
        if role not in ("user", "assistant"):
            continue
        text = str(m.get("content", "")).strip()
        if not text:
            continue
        bedrock_msgs.append({"role": role, "content": [{"text": text}]})
    if not bedrock_msgs or bedrock_msgs[-1]["role"] != "user":
        raise ValueError("Last message must be a non-empty user message")

    resp = client.converse(
        modelId=model_id,
        system=[{"text": SYSTEM_PROMPT}],
        messages=bedrock_msgs,
        inferenceConfig={"maxTokens": max_tokens, "temperature": 0.4},
    )
    content_blocks = resp.get("output", {}).get("message", {}).get("content", [])
    return "\n".join(b.get("text", "") for b in content_blocks if "text" in b).strip()


def _extract_bearer(headers: Dict[str, str]) -> str:
    for k, v in headers.items():
        if k.lower() == "authorization" and v.lower().startswith("bearer "):
            return v[7:].strip()
    return ""


def _get_header(headers: Dict[str, str], name: str) -> str:
    low = name.lower()
    for k, v in headers.items():
        if k.lower() == low:
            return v
    return ""


def handle_request(
    event: Dict[str, Any],
    store: Optional[Any] = None,
    llm_fn: Any = invoke_bedrock_chat,
    webhook_secret: Optional[str] = None,
) -> Dict[str, Any]:
    headers = event.get("headers") or {}
    origin = _get_header(headers, "origin")
    http_ctx = event.get("requestContext", {}).get("http", {})
    method = (http_ctx.get("method") or event.get("httpMethod") or "GET").upper()
    path = (event.get("rawPath") or event.get("path") or "/").rstrip("/") or "/"
    qs = event.get("queryStringParameters") or {}

    if method == "OPTIONS":
        return _response(200, {"ok": True}, origin)

    if method == "GET" and path in ("/", "/health"):
        return _response(
            200,
            {
                "status": "ONLINE",
                "service": "DAXDA AI Metered Chat & Stripe Fulfillment API",
                "region": AWS_REGION,
                "pricing": {
                    "standard_credits": 1,
                    "deep_reasoning_credits": 25,
                    "usd_per_credit": 0.0008,
                },
            },
            origin,
        )

    store = store or DynamoKeyStore()

    # 1. Stripe Webhook: checkout.session.completed -> mint API key & credit balance
    if method == "POST" and path == "/stripe/webhook":
        raw_body = event.get("body") or ""
        if event.get("isBase64Encoded"):
            import base64
            payload_bytes = base64.b64decode(raw_body)
        else:
            payload_bytes = raw_body.encode("utf-8")

        sig_header = _get_header(headers, "stripe-signature")
        secret = webhook_secret if webhook_secret is not None else STRIPE_WEBHOOK_SECRET
        if not verify_stripe_signature(payload_bytes, sig_header, secret):
            return _response(400, {"error": "Invalid Stripe-Signature"}, origin)

        try:
            evt = json.loads(payload_bytes.decode("utf-8"))
        except Exception:
            return _response(400, {"error": "Malformed JSON"}, origin)

        if evt.get("type") == "checkout.session.completed":
            session = evt.get("data", {}).get("object", {})
            session_id = session.get("id", "")
            payment_status = session.get("payment_status", "")
            amount_total = int(session.get("amount_total") or 0)
            email = (
                (session.get("customer_details") or {}).get("email")
                or session.get("customer_email")
                or ""
            )
            if payment_status == "paid" and amount_total > 0 and session_id:
                credits = credits_for_amount_cents(amount_total)
                provisioned = store.provision_key_for_session(
                    session_id=session_id,
                    customer_email=email,
                    amount_total_cents=amount_total,
                    credits=credits,
                )
                return _response(200, {"received": True, "provisioned": provisioned}, origin)

        return _response(200, {"received": True, "ignored": True}, origin)

    # 2. One-time API key claim after checkout redirect
    if method == "GET" and path == "/keys/claim":
        session_id = (qs.get("session_id") or "").strip()
        if not session_id:
            return _response(400, {"error": "Missing session_id"}, origin)
        claimed = store.claim_key_for_session(session_id)
        if not claimed:
            return _response(404, {"error": "Checkout session not found or not yet settled"}, origin)
        return _response(200, claimed, origin)

    # 3. Check remaining credits
    if method == "GET" and path == "/credits":
        api_key = _extract_bearer(headers)
        if not api_key:
            return _response(401, {"error": "Missing Bearer API key"}, origin)
        info = store.get_key_info(api_key)
        if not info:
            return _response(401, {"error": "Invalid API key"}, origin)
        return _response(200, info, origin)

    # 4. Metered Chat endpoint
    if method == "POST" and path == "/chat":
        api_key = _extract_bearer(headers)
        if not api_key:
            return _response(401, {"error": "Missing Bearer API key"}, origin)

        try:
            body = json.loads(event.get("body") or "{}")
        except Exception:
            return _response(400, {"error": "Invalid JSON body"}, origin)

        model_key = body.get("model") or "daxda-cl16-4"
        cfg = MODEL_CONFIG.get(model_key, MODEL_CONFIG["daxda-cl16-4"])
        credit_cost = int(cfg["credits"])
        messages = body.get("messages") or []
        if not isinstance(messages, list) or not messages:
            return _response(400, {"error": "messages array is required"}, origin)

        ok, remaining, reason = store.deduct_credits(api_key, credit_cost)
        if not ok:
            status = 402 if reason == "INSUFFICIENT_CREDITS" else (403 if reason == "KEY_SUSPENDED" else 401)
            return _response(
                status,
                {"error": reason, "credits_remaining": remaining, "credits_required": credit_cost},
                origin,
            )

        try:
            reply_text = llm_fn(cfg["model_id"], messages, cfg["max_tokens"])
        except Exception as e:
            store.refund_credits(api_key, credit_cost)
            return _response(502, {"error": f"Model inference failed (credits refunded): {e}"}, origin)

        receipt = hashlib.sha256(f"{model_key}:{credit_cost}:{remaining}:{reply_text}".encode("utf-8")).hexdigest()[:16]
        return _response(
            200,
            {
                "reply": reply_text,
                "model": model_key,
                "credits_charged": credit_cost,
                "credits_remaining": remaining,
                "merkle_receipt": receipt,
            },
            origin,
        )

    return _response(404, {"error": f"Route not found: {method} {path}"}, origin)


def lambda_handler(event: Dict[str, Any], context: Any = None) -> Dict[str, Any]:
    return handle_request(event)
