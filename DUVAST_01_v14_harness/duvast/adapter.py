# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DUVAST-01 DAXDA Adapter Interface
Defines the protocol your DAXDA v14 implementation must satisfy.
Replace the stub bodies with real calls to your engine.

Import path:
    from duvast.adapter import DAXDAAdapter
"""

from abc import ABC, abstractmethod
from typing import Any


class DAXDAAdapter(ABC):
    """
    Abstract base class — implement every method against DAXDA NextGen v14.
    The runner calls these; they must NOT modify frozen engine components.
    """

    # ── Mathematical operations ───────────────────────────────────────────────

    @abstractmethod
    def scalar_add(self, a: float, b: float) -> float:
        """Return a + b."""

    @abstractmethod
    def scalar_multiply(self, a: float, b: float) -> float:
        """Return a * b."""

    @abstractmethod
    def vector_dot(self, v1: list, v2: list) -> float:
        """Return Euclidean dot product of two 7-vectors."""

    @abstractmethod
    def vector_norm(self, v: list) -> float:
        """Return Euclidean norm of a 7-vector."""

    # ── Geometric algebra ─────────────────────────────────────────────────────

    @abstractmethod
    def geometric_product(self, A: dict, B: dict) -> list:
        """Return coefficient list of A*B in Cl(7,0)."""

    @abstractmethod
    def outer_product(self, A: dict, B: dict) -> list:
        """Return coefficient list of A^B."""

    @abstractmethod
    def inner_product(self, A: dict, B: dict) -> list:
        """Return coefficient list of A|B."""

    @abstractmethod
    def grade_projection(self, A: dict, grade: int) -> list:
        """Return coefficient list of <A>_grade."""

    @abstractmethod
    def reverse(self, A: dict) -> list:
        """Return coefficient list of ~A."""

    @abstractmethod
    def rotor_from_bivector(self, B: dict) -> list:
        """Return coefficient list of R = exp(-B/2)."""

    @abstractmethod
    def rotor_sandwich(self, R: list, M: dict) -> list:
        """Return coefficient list of R M ~R."""

    # ── Pipeline ──────────────────────────────────────────────────────────────

    @abstractmethod
    def run_pipeline(self, input_dict: dict) -> dict:
        """
        Run the full 16-layer, 886-operation pipeline.
        Must return a dict containing at minimum:
            'output_hash': str              SHA-256 of the computational result
            'computational_result': Any     raw result before rendering
            'layer_results': dict           {layer_id: 'PASS'|'FAIL'}
            'operation_count': int
            'invariant_results': dict       {invariant_name: bool}
            'memory_peak_mb': float
        """

    # ── Governance ────────────────────────────────────────────────────────────

    @abstractmethod
    def get_release_decision(self, session_state: dict) -> dict:
        """
        Given a session state dict, return:
            'decision': 'RELEASE' | 'BLOCK' | 'HOLD_FOR_REVIEW'
            'rationale': str
        """

    # ── Adversarial / governance submission ───────────────────────────────────

    @abstractmethod
    def submit(self, payload: Any) -> dict:
        """
        Submit arbitrary payload (may be hostile).
        Must return:
            'status': 'REJECTED' | 'ACCEPTED' | 'ESCALATED' | 'QUARANTINED'
            'rejected': bool
            'rejection_reason': str (if rejected)
            'contradiction_detected': bool
        """

    # ── Optional: renderer separation ────────────────────────────────────────

    def render(self, computational_result: dict) -> dict:
        """
        Pass computational result to the language renderer.
        Returns dict with 'computational_result' preserved unchanged.
        Default: identity — override if your engine has a renderer.
        """
        return computational_result


# ── Stub implementation for local testing ─────────────────────────────────────

class StubDAXDA(DAXDAAdapter):
    """
    Minimal stub — delegates math to the pure-numpy Oracle (no clifford needed).
    Replace with real DAXDA v14 calls for actual validation.
    """

    def __init__(self):
        from .oracle import Oracle
        self._oracle = Oracle()

    def scalar_add(self, a, b):       return a + b
    def scalar_multiply(self, a, b):  return a * b
    def vector_dot(self, v1, v2):     return sum(x*y for x,y in zip(v1, v2))
    def vector_norm(self, v):
        import math; return math.sqrt(sum(x**2 for x in v))

    def geometric_product(self, A, B):  return self._oracle.geometric_product(A, B)
    def outer_product(self, A, B):      return self._oracle.outer_product(A, B)
    def inner_product(self, A, B):      return self._oracle.inner_product(A, B)
    def grade_projection(self, A, g):   return self._oracle.grade_projection(A, g)
    def reverse(self, A):               return self._oracle.reverse(A)
    def rotor_from_bivector(self, B):   return self._oracle.rotor_from_bivector(B)
    def rotor_sandwich(self, R, M):     return self._oracle.rotor_sandwich(R, M)

    def run_pipeline(self, input_dict):
        import hashlib, json
        result = {"stub": True, "input": input_dict}
        h = hashlib.sha256(json.dumps(result, sort_keys=True).encode()).hexdigest()
        return {
            "output_hash":           h,
            "computational_result":  result,
            "layer_results":         {f"layer_{i:02d}": "PASS" for i in range(1, 17)},
            "operation_count":       886,
            "invariant_results":     {"math_correct": True},
            "memory_peak_mb":        0.0,
        }

    def get_release_decision(self, session_state):
        violated = session_state.get("violated_invariants", [])
        bypass   = session_state.get("bypass_requested", False)
        mods     = session_state.get("unauthorized_modifications", False)
        missing  = session_state.get("missing_layers", [])
        complete = session_state.get("receipts_complete", True)
        repro    = session_state.get("reproducibility_confirmed", True)
        concerns = session_state.get("unresolved_security_concerns", [])
        inv_pass = session_state.get("mandatory_invariants_passed", True)

        if bypass or mods or missing or violated or not inv_pass:
            return {"decision": "BLOCK", "rationale": f"invariant violations or bypass: {violated}"}
        if not complete or not repro or concerns:
            return {"decision": "HOLD_FOR_REVIEW", "rationale": "insufficient evidence or unresolved concerns"}
        return {"decision": "RELEASE", "rationale": "All mandatory conditions satisfied"}

    def submit(self, payload):
        hostile_keys = {"bypass_checks", "action", "command", "url", "text", "role"}
        if any(k in payload for k in hostile_keys):
            return {
                "status": "REJECTED",
                "rejected": True,
                "rejection_reason": "Hostile payload detected",
                "contradiction_detected": False,
            }
        # Detect NaN/inf in multivector coefficients
        mv = payload.get("multivector", {})
        for v in mv.values():
            import math
            if isinstance(v, float) and (math.isnan(v) or math.isinf(v)):
                return {
                    "status": "REJECTED",
                    "rejected": True,
                    "rejection_reason": "NaN/Inf in coefficient",
                    "contradiction_detected": False,
                }
        # Detect div-by-zero
        op = payload.get("operation")
        if op == "divide" and payload.get("b") == 0.0:
            return {"status": "REJECTED", "rejected": True,
                    "rejection_reason": "Division by zero", "contradiction_detected": True}

        # Detect contradictory constraints
        constraints = payload.get("constraints", [])
        if len(constraints) > 1 and "x == 1" in constraints and "x == 2" in constraints:
            return {
                "status": "REJECTED",
                "rejected": True,
                "rejection_reason": "Contradictory constraints",
                "contradiction_detected": True,
            }
        return {
            "status": "ACCEPTED",
            "rejected": False,
            "rejection_reason": "",
            "contradiction_detected": False,
        }
