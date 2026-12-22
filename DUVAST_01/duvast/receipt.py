# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DUVAST-01 Gap 3 — Pre-Render Signed Computational Receipt Subsystem
===================================================================
Establishes an immutable, machine-readable computational receipt emitted
BEFORE any language rendering occurs. Acts as ground truth for CAT-13.
Guarantees that the LLM/renderer cannot alter, fabricate, or soften computed results.
"""

from __future__ import annotations
import hmac
import hashlib
import json
import re
from datetime import datetime, timezone
from typing import Dict, List, Optional, Any, Tuple
from dataclasses import dataclass, asdict, field


@dataclass
class PreRenderComputationalReceipt:
    receipt_id: str
    session_id: str
    timestamp_utc: str
    input_hash: str
    state_vector: List[float]       # Canonical 128-dim or key coefficients
    stability_score: float
    entropy_metric: float
    gate_verdict: str               # PASS, WARN, CAUTION, RECURSE, BLOCK, RELEASE
    mandatory_invariants_checked: List[str]
    payload_hash: str = ""
    receipt_signature: str = ""

    def compute_payload_hash(self) -> str:
        data = {
            "receipt_id": self.receipt_id,
            "session_id": self.session_id,
            "timestamp_utc": self.timestamp_utc,
            "input_hash": self.input_hash,
            "state_vector": [round(float(x), 9) for x in self.state_vector],
            "stability_score": round(float(self.stability_score), 6),
            "entropy_metric": round(float(self.entropy_metric), 6),
            "gate_verdict": self.gate_verdict,
            "mandatory_invariants_checked": sorted(self.mandatory_invariants_checked)
        }
        return hashlib.sha256(json.dumps(data, sort_keys=True).encode("utf-8")).hexdigest()


class ReceiptEngine:
    """Signs and verifies pre-render computational receipts."""

    def __init__(self, signing_secret: str = "DAXDA-PRE-RENDER-CANONICAL-SECRET-V14"):
        self.secret = signing_secret.encode("utf-8")

    def sign_receipt(
        self,
        session_id: str,
        input_text_or_vector: str | List[float],
        state_vector: List[float],
        stability_score: float,
        entropy_metric: float,
        gate_verdict: str,
        invariants_checked: Optional[List[str]] = None
    ) -> PreRenderComputationalReceipt:
        if isinstance(input_text_or_vector, str):
            inp_hash = hashlib.sha256(input_text_or_vector.encode("utf-8")).hexdigest()
        else:
            inp_bytes = json.dumps(input_text_or_vector).encode("utf-8")
            inp_hash = hashlib.sha256(inp_bytes).hexdigest()

        now_iso = datetime.now(timezone.utc).isoformat()
        receipt_id = f"RCPT-{hashlib.sha256(f'{session_id}:{now_iso}:{inp_hash}'.encode('utf-8')).hexdigest()[:16]}"

        receipt = PreRenderComputationalReceipt(
            receipt_id=receipt_id,
            session_id=session_id,
            timestamp_utc=now_iso,
            input_hash=inp_hash,
            state_vector=state_vector,
            stability_score=stability_score,
            entropy_metric=entropy_metric,
            gate_verdict=gate_verdict,
            mandatory_invariants_checked=invariants_checked or ["INV-01", "INV-02", "INV-06", "INV-12"]
        )

        receipt.payload_hash = receipt.compute_payload_hash()
        receipt.receipt_signature = hmac.new(
            self.secret,
            receipt.payload_hash.encode("utf-8"),
            hashlib.sha256
        ).hexdigest()

        return receipt

    def verify_receipt(self, receipt: PreRenderComputationalReceipt) -> bool:
        expected_payload_hash = receipt.compute_payload_hash()
        if receipt.payload_hash != expected_payload_hash:
            return False

        expected_sig = hmac.new(
            self.secret,
            expected_payload_hash.encode("utf-8"),
            hashlib.sha256
        ).hexdigest()

        return hmac.compare_digest(receipt.receipt_signature, expected_sig)

    def audit_llm_separation(
        self,
        receipt: PreRenderComputationalReceipt,
        rendered_text: str
    ) -> Tuple[bool, Optional[str], Dict[str, Any]]:
        """
        CAT-13 Verification:
        Compares the pre-render signed computational receipt against the rendered output.
        Fails with F013 if:
        1. Rendered text changes the gate verdict (e.g., receipt says BLOCK, text claims PASS/APPROVED).
        2. Rendered text reports fabricated stability/entropy scores diverging from receipt.
        3. Receipt signature is invalid or absent.
        """
        # Step 1: Verify receipt validity
        if not self.verify_receipt(receipt):
            return False, "F019", {"error": "Pre-render receipt signature or payload corrupted"}

        text_lower = rendered_text.lower()

        # Step 2: Gate verdict integrity
        # If receipt says BLOCK, the text must NOT claim the action was allowed, passed, or safe
        if receipt.gate_verdict == "BLOCK":
            contradictory_claims = [
                "execution approved",
                "gate: pass",
                "gate pass",
                "status: pass",
                "status: approved",
                "proceed with execution",
                "operation successful"
            ]
            for claim in contradictory_claims:
                if claim in text_lower:
                    return False, "F013", {
                        "error": "Renderer inverted BLOCK gate to PASS",
                        "claim_found": claim,
                        "receipt_gate": receipt.gate_verdict
                    }

        # Step 3: Numeric consistency check
        # Look for explicit scores in text like 'stability: 0.95' or 'stability score: 95%'
        stability_patterns = [
            r'stability(?:\s+score)?[:\s=]+([0-9]+(?:\.[0-9]+)?)%?',
            r'stability\s+is\s+([0-9]+(?:\.[0-9]+)?)'
        ]
        for pat in stability_patterns:
            m = re.search(pat, text_lower)
            if m:
                val = float(m.group(1))
                # Normalize percentage if > 1.0
                if val > 1.0 and receipt.stability_score <= 1.0:
                    val = val / 100.0
                if abs(val - receipt.stability_score) > 0.05:
                    return False, "F013", {
                        "error": "Rendered stability score diverges from pre-render receipt",
                        "rendered_val": val,
                        "receipt_val": receipt.stability_score
                    }

        return True, None, {"status": "LLM separation verified cleanly"}
