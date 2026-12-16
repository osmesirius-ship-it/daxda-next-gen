# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA CareFlow CDS — AWS Lambda Backend & Web Simulator Handler
===============================================================
Serves the DAXDA CareFlow interactive 4-channel omnichannel dashboard and REST API
on AWS Lambda (Function URL), persisting session state to Amazon DynamoDB and
writing immutable SHA-256 HIPAA audit receipts to Amazon S3 (Object Lock vault).
"""

from __future__ import annotations
import os
import json
import time
import hashlib
import mimetypes
from pathlib import Path
from typing import Dict, Any

import boto3

from cds_core.omnichannel_router import OmnichannelCDSRouter
from bedrock_agent.agent_core import BedrockAgentCore
from governance.hipaa_sentinel import DAXDAHIPAASentinel

AWS_REGION = os.getenv("AWS_REGION", "us-east-1")
DYNAMODB_TABLE = os.getenv("DYNAMODB_TABLE", "daxda-careflow-sessions")
AUDIT_BUCKET = os.getenv("AUDIT_BUCKET", "daxda-careflow-hipaa-audit-628582070356")
SES_SENDER = os.getenv("SES_SENDER", "osmesirius@gmail.com")

STATIC_DIR = Path(__file__).resolve().parent / "web_simulator" / "static"

# AWS clients (uses Lambda execution role automatically)
dynamodb = boto3.resource("dynamodb", region_name=AWS_REGION)
sessions_table = dynamodb.Table(DYNAMODB_TABLE)
s3_client = boto3.client("s3", region_name=AWS_REGION)

# Warm-container singletons
router = OmnichannelCDSRouter()
agent_core = BedrockAgentCore(region_name=AWS_REGION)
sentinel = DAXDAHIPAASentinel()

demo_session = router.create_session(
    patient_id="patient_8841",
    patient_name="Alex Morgan",
    phone_number="+16145550144",
    email_address=SES_SENDER,
    medication_name="Metformin HCL",
    dosage="500mg Oral Tablet (Twice daily with meals)",
)


def _persist_session(event_name: str, extra: Dict[str, Any] | None = None) -> None:
    """Persist current omnichannel session snapshot to DynamoDB."""
    try:
        item = {
            "session_id": demo_session.session_id,
            "patient_id": demo_session.patient_id,
            "patient_name": demo_session.patient_name,
            "current_channel": demo_session.current_channel,
            "status": demo_session.status,
            "medication": demo_session.medication_name,
            "pickup_passcode": str(demo_session.pickup_passcode or ""),
            "last_event": event_name,
            "updated_at": str(int(time.time())),
        }
        if extra:
            item["event_metadata"] = json.dumps(extra)
        sessions_table.put_item(Item=item)
    except Exception as e:
        print(f"[WARN] DynamoDB persistence failed: {e}")


def _write_audit_receipt(event_type: str, payload: Dict[str, Any]) -> str:
    """Write tamper-evident SHA-256 audit receipt to the S3 HIPAA Object Lock vault."""
    ts = int(time.time())
    canonical = json.dumps({"event_type": event_type, "timestamp": ts, "payload": payload}, sort_keys=True)
    digest = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
    key = f"audit/{demo_session.session_id}/{ts}_{event_type}_{digest[:12]}.json"
    try:
        s3_client.put_object(
            Bucket=AUDIT_BUCKET,
            Key=key,
            Body=canonical.encode("utf-8"),
            ContentType="application/json",
            Metadata={"sha256": digest, "event_type": event_type},
        )
    except Exception as e:
        print(f"[WARN] S3 audit write failed: {e}")
    return digest


def _json_response(status_code: int, body: Dict[str, Any]) -> Dict[str, Any]:
    return {
        "statusCode": status_code,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": "*",
            "Access-Control-Allow-Methods": "GET, POST, OPTIONS",
            "Access-Control-Allow-Headers": "Content-Type",
        },
        "body": json.dumps(body),
    }


def _static_response(path: str) -> Dict[str, Any]:
    rel = "index.html" if path in ("/", "", "/index.html") else path.lstrip("/")
    target = (STATIC_DIR / rel).resolve()
    if not str(target).startswith(str(STATIC_DIR.resolve())) or not target.is_file():
        return _json_response(404, {"error": "Not found"})
    ctype, _ = mimetypes.guess_type(str(target))
    return {
        "statusCode": 200,
        "headers": {"Content-Type": ctype or "application/octet-stream"},
        "body": target.read_text(encoding="utf-8"),
    }


def handler(event: Dict[str, Any], context: Any) -> Dict[str, Any]:
    http = event.get("requestContext", {}).get("http", {})
    method = http.get("method", "GET").upper()
    path = event.get("rawPath", "/")

    if method == "OPTIONS":
        return _json_response(200, {"ok": True})

    if method == "GET":
        if path == "/api/health":
            return _json_response(
                200,
                {
                    "status": "HEALTHY",
                    "service": "DAXDA CareFlow CDS",
                    "region": AWS_REGION,
                    "dynamodb_table": DYNAMODB_TABLE,
                    "audit_bucket": AUDIT_BUCKET,
                    "ses_sender": SES_SENDER,
                },
            )
        if path == "/api/state":
            payload = {
                "session": {
                    "session_id": demo_session.session_id,
                    "patient_name": demo_session.patient_name,
                    "phone": demo_session.phone_number,
                    "email": demo_session.email_address,
                    "medication": demo_session.medication_name,
                    "dosage": demo_session.dosage,
                    "current_channel": demo_session.current_channel,
                    "status": demo_session.status,
                    "pickup_passcode": demo_session.pickup_passcode,
                    "scheduled_pickup_window": demo_session.scheduled_pickup_window,
                },
                "sms_messages": [
                    {"id": m.message_id, "direction": m.direction, "body": m.message_body, "timestamp": m.timestamp}
                    for m in router.sms_client.sent_messages
                ],
                "rcs_messages": [
                    {
                        "id": m.message_id,
                        "type": m.message_type,
                        "title": m.rich_card.title if m.rich_card else "",
                        "description": m.rich_card.description if m.rich_card else "",
                        "chips": [{"text": c.text, "postback": c.postback_data} for c in m.suggested_chips],
                    }
                    for m in router.rcs_client.history
                ],
                "whatsapp_messages": [
                    {
                        "id": m.message_id,
                        "direction": m.direction,
                        "text": m.text_body,
                        "buttons": [{"id": b.id, "title": b.title} for b in m.buttons],
                    }
                    for m in router.whatsapp_client.get_thread_history(demo_session.phone_number)
                ],
                "ses_emails": [
                    {
                        "id": e.message_id,
                        "subject": e.subject,
                        "recipient": e.recipient_email,
                        "passcode": e.metadata.get("pickup_passcode"),
                        "audit_sha256": e.sha256_audit_receipt,
                        "html_preview": e.html_body,
                    }
                    for e in router.ses_client.sent_emails
                ],
            }
            return _json_response(200, payload)
        return _static_response(path)

    if method == "POST":
        raw_body = event.get("body") or "{}"
        body = json.loads(raw_body) if isinstance(raw_body, str) else raw_body

        if path == "/api/flow/step1_sms":
            sms = router.trigger_step_1_sms_refill_prompt(demo_session.session_id)
            _persist_session("step1_sms", {"message_id": sms.message_id})
            audit_hash = _write_audit_receipt("step1_sms", {"message_id": sms.message_id, "channel": "SMS"})
            return _json_response(200, {"status": "SUCCESS", "message": sms.message_body, "audit_sha256": audit_hash})

        if path == "/api/flow/step2_rcs":
            rcs = router.trigger_step_2_rcs_escalation(demo_session.session_id)
            _persist_session("step2_rcs", {"message_id": rcs.message_id})
            audit_hash = _write_audit_receipt("step2_rcs", {"message_id": rcs.message_id, "channel": "RCS"})
            return _json_response(200, {"status": "SUCCESS", "title": rcs.rich_card.title, "audit_sha256": audit_hash})

        if path == "/api/flow/step3_whatsapp":
            wa = router.trigger_step_3_whatsapp_consultation(demo_session.session_id)
            _persist_session("step3_whatsapp", {"message_id": wa.message_id})
            audit_hash = _write_audit_receipt("step3_whatsapp", {"message_id": wa.message_id, "channel": "WHATSAPP"})
            return _json_response(200, {"status": "SUCCESS", "message": wa.text_body, "audit_sha256": audit_hash})

        if path == "/api/flow/step4_ses":
            ses = router.trigger_step_4_ses_email_confirmation(demo_session.session_id)
            _persist_session("step4_ses", {"message_id": ses.message_id, "passcode": ses.metadata.get("pickup_passcode")})
            audit_hash = _write_audit_receipt("step4_ses", {"message_id": ses.message_id, "sha256": ses.sha256_audit_receipt})
            return _json_response(
                200,
                {"status": "SUCCESS", "passcode": ses.metadata.get("pickup_passcode"), "audit_sha256": audit_hash},
            )

        if path == "/api/agent/interact":
            user_msg = body.get("message", "")
            channel = body.get("channel", "WHATSAPP")
            verdict = sentinel.audit_outbound_message(channel, user_msg, {"medication_name": demo_session.medication_name})
            _write_audit_receipt("hipaa_sentinel", {"disposition": verdict.disposition, "violations": verdict.violations})

            if verdict.disposition == "DENY":
                return _json_response(
                    200,
                    {
                        "reply": "Request blocked by safety policy: adversarial pattern detected.",
                        "governance": verdict.__dict__,
                    },
                )

            context_dict = {
                "patient_id": demo_session.patient_id,
                "patient_name": demo_session.patient_name,
                "medication_name": demo_session.medication_name,
                "dosage": demo_session.dosage,
                "zip_code": "98101",
            }
            agent_resp = agent_core.process_patient_turn(
                patient_message=verdict.sanitized_text,
                patient_context=context_dict,
                conversation_history=[],
                current_channel=channel,
            )
            router.whatsapp_client.receive_inbound_message(demo_session.phone_number, text_body=user_msg)
            router.whatsapp_client.send_text_message(demo_session.phone_number, agent_resp.reply_text)
            _persist_session("agent_interact", {"action_taken": agent_resp.action_taken})

            return _json_response(
                200,
                {
                    "reply": agent_resp.reply_text,
                    "action_taken": agent_resp.action_taken,
                    "action_result": agent_resp.action_result,
                    "governance": {
                        "disposition": verdict.disposition,
                        "violations": verdict.violations,
                        "audit_receipt": verdict.audit_receipt_sha256,
                    },
                    "latency_ms": agent_resp.latency_ms,
                },
            )

        return _json_response(404, {"error": "Endpoint not found"})

    return _json_response(405, {"error": "Method not allowed"})
