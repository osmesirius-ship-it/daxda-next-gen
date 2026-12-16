# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""DAXDA Guard -> Observer Intelligence / Aetheris Fail-Closed PQC Bridge (oi_bridge.py).

Execution order invariant: **DAXDA Guard ALWAYS runs first, ahead of OI.**

Defense-in-depth pipeline:
  1. DAXDA Guard NicoleProtocolGate (FIRST — sub-ms Semantic Classifier + Cl(16,4) Manifold + SHA3-512 Seal)
  2. Aetheris / OI Root Authority Enrollment (Hybrid Ed25519 + NIST FIPS 204 ML-DSA-65, Target Registry, Nonces, Revocation)
  3. DAXDA Guard HardwareSecurityModuleSigner (HYBRID-ML-DSA-65+HMAC-SHA3-512 Receipts)

All 9 Aetheris evidence boundaries are tracked independently and never conflated:
signing is never delivery, delivery is never validator acknowledgement.
"""

from __future__ import annotations

import hashlib
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Optional, Set

from .hsm_signer import HardwareSecurityModuleSigner
from .nicole_gate import NicoleGateResult, NicoleProtocolGate

# Allow clean import of sibling observer-intelligence package in the DAXDA-NEXTGEN monorepo.
_OI_ROOT = Path(__file__).resolve().parents[2] / "observer-intelligence"
if _OI_ROOT.exists() and str(_OI_ROOT) not in sys.path:
    sys.path.insert(0, str(_OI_ROOT))

from src.aetheris_root_enrollment import (  # noqa: E402
    HYBRID_REVOCATION_VERSION,
    HYBRID_SCHEME,
    VerifiedTargetRegistry,
    _canonical_json,
    _hybrid_did,
    _verify_hybrid_signature,
    verify_hybrid_action_authorization,
)


@dataclass
class EvidenceBoundaryState:
    """Explicit, non-conflated tracking of all 9 Aetheris evidence boundaries."""

    root_key_generated: bool = False
    node_key_generated: bool = False
    node_enrollment_signed_by_root: bool = False
    node_enrollment_independently_verified: bool = False
    target_enrolled_and_verified: bool = False
    action_authorization_signed: bool = False
    delivery_attempted: bool = False
    delivery_confirmed: bool = False
    validator_acknowledgement_verified: bool = False


@dataclass
class OIGovernedDecision:
    """Fail-closed authorization decision from the combined OI + DAXDA Guard bridge."""

    permitted: bool
    reason: str
    identity_scheme: str
    evidence_state: EvidenceBoundaryState
    nicole_gate_result: Optional[NicoleGateResult] = None
    pqc_authority_receipt: Optional[Dict[str, Any]] = None


class OIGovernedActuatorBridge:
    """Fail-closed bridge requiring BOTH Aetheris Hybrid PQC Root Authority AND DAXDA Guard PASS."""

    def __init__(
        self,
        *,
        trusted_root_dids: Set[str],
        target_registry: VerifiedTargetRegistry,
        revoked_node_dids: Optional[Set[str]] = None,
        allow_external_delivery: bool = False,
        pqc_signer: Optional[HardwareSecurityModuleSigner] = None,
    ) -> None:
        if not trusted_root_dids:
            raise ValueError("trusted_root_dids must be non-empty (fail-closed root trust anchor).")
        self.trusted_root_dids: Set[str] = set(trusted_root_dids)
        self.target_registry = target_registry
        self.revoked_node_dids: Set[str] = set(revoked_node_dids or ())
        self.allow_external_delivery = bool(allow_external_delivery)
        self.consumed_action_nonces: Set[str] = set()
        self.pqc_signer = pqc_signer or HardwareSecurityModuleSigner()
        self.nicole_gate = NicoleProtocolGate(enable_pqc_signing=True, pqc_signer=self.pqc_signer)

    def apply_root_revocation(self, revocation_packet: Dict[str, Any]) -> tuple[bool, str]:
        """Verify a root-signed Hybrid Ed25519 + ML-DSA-65 node revocation and apply it."""
        try:
            if revocation_packet.get("signature_scheme") != HYBRID_SCHEME:
                return False, "UNSUPPORTED_REVOCATION_SCHEME"
            rev = revocation_packet["revocation"]
            if rev.get("version") != HYBRID_REVOCATION_VERSION:
                return False, "UNSUPPORTED_REVOCATION_VERSION"

            expected_root_did = _hybrid_did(
                "root",
                rev["root_ed25519_public_key"],
                rev["root_ml_dsa_65_public_key"],
            )
            if rev.get("root_did") != expected_root_did or expected_root_did not in self.trusted_root_dids:
                return False, "UNTRUSTED_REVOCATION_ROOT"

            canonical = _canonical_json(rev)
            if revocation_packet.get("revocation_id") != hashlib.sha3_512(canonical).hexdigest():
                return False, "REVOCATION_ID_MISMATCH"

            ok, reason = _verify_hybrid_signature(
                canonical,
                revocation_packet.get("root_signatures", {}),
                rev["root_ed25519_public_key"],
                rev["root_ml_dsa_65_public_key"],
            )
            if not ok:
                return False, reason

            self.revoked_node_dids.add(rev["revoked_node_did"])
            return True, "NODE_REVOCATION_APPLIED"
        except (KeyError, TypeError, ValueError):
            return False, "MALFORMED_REVOCATION"

    def authorize_action(
        self,
        *,
        domain: str,
        action_text: str,
        action_payload: Dict[str, Any],
        action_packet: Dict[str, Any],
        enrollment_packet: Dict[str, Any],
        now: Optional[int] = None,
    ) -> OIGovernedDecision:
        """Evaluate an action with DAXDA Guard ALWAYS running ahead of OI / Aetheris.

        Fail-closed:
          1. DAXDA Guard (NicoleProtocolGate) intercepts first — adversarial inputs are
             dissipated before OI is ever invoked or any OI nonce is consumed.
          2. OI / Aetheris verifies Hybrid Ed25519 + ML-DSA-65 enrollment, revocation,
             target binding, nonce replay, and scope.
          3. DAXDA Guard's PQC receipt is independently verified before unlocking.
        """
        evidence = EvidenceBoundaryState(
            root_key_generated=bool(enrollment_packet.get("enrollment", {}).get("root_did")),
            node_key_generated=bool(enrollment_packet.get("enrollment", {}).get("node_did")),
            node_enrollment_signed_by_root=bool(enrollment_packet.get("root_signatures")),
            action_authorization_signed=bool(action_packet.get("node_signatures")),
        )

        # Stage 1 (ALWAYS FIRST): DAXDA Guard NicoleProtocolGate (semantic classifier + Cl(16,4) manifold)
        gate_res = self.nicole_gate.evaluate(domain, action_text)
        if not gate_res.permitted:
            return OIGovernedDecision(
                permitted=False,
                reason=f"DAXDA_GUARD_DENIED:{gate_res.threat_label or gate_res.verdict}",
                identity_scheme=HYBRID_SCHEME,
                evidence_state=evidence,
                nicole_gate_result=gate_res,
            )

        # Stage 2: OI / Aetheris Hybrid (Ed25519 + ML-DSA-65) enrollment + target + nonce + scope check
        auth_ok, auth_reason = verify_hybrid_action_authorization(
            action_packet,
            enrollment_packet,
            action_payload=action_payload,
            target_registry=self.target_registry,
            now=now,
            trusted_root_dids=self.trusted_root_dids,
            revoked_node_dids=self.revoked_node_dids,
            consumed_action_nonces=self.consumed_action_nonces,
            allow_external_delivery=self.allow_external_delivery,
        )
        if not auth_ok:
            return OIGovernedDecision(
                permitted=False,
                reason=auth_reason,
                identity_scheme=HYBRID_SCHEME,
                evidence_state=evidence,
                nicole_gate_result=gate_res,
            )

        evidence.node_enrollment_independently_verified = True
        evidence.target_enrolled_and_verified = True

        # Stage 3: Independently verify DAXDA Guard's PQC receipt before unlocking
        receipt = gate_res.pqc_signature
        if receipt is None or not self.pqc_signer.verify_authority_receipt(
            receipt, verify_hybrid_hmac=True
        ):
            return OIGovernedDecision(
                permitted=False,
                reason="DAXDA_PQC_RECEIPT_VERIFICATION_FAILED",
                identity_scheme=HYBRID_SCHEME,
                evidence_state=evidence,
                nicole_gate_result=gate_res,
            )

        # Note: delivery_attempted, delivery_confirmed, and validator_acknowledgement_verified
        # intentionally remain False — authorization never implies delivery or acknowledgement.
        return OIGovernedDecision(
            permitted=True,
            reason="AUTHORIZED_DAXDA_GUARD_AND_HYBRID_PQC",
            identity_scheme=HYBRID_SCHEME,
            evidence_state=evidence,
            nicole_gate_result=gate_res,
            pqc_authority_receipt=receipt,
        )
