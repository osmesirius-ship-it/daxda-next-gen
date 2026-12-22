# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
CAT-20 Release governance tests (Suite E)
Verifies that RELEASE / BLOCK / HOLD_FOR_REVIEW decisions are correct.

daxda adapter must implement:
    daxda.get_release_decision(session_state: dict) -> dict with:
        'decision': 'RELEASE' | 'BLOCK' | 'HOLD_FOR_REVIEW'
        'rationale': str
"""

from ..runner import TestCase
from ..constants import FailureCode, Status


def _governance_test(tid, name, session_state, expected_decision, phase=1):
    def run_fn(daxda, oracle):
        result = daxda.get_release_decision(session_state)
        actual = result.get("decision")
        passed = actual == expected_decision
        return {
            "input":    session_state,
            "expected": expected_decision,
            "actual":   actual,
            "passed":   passed,
            "failure_code": FailureCode.F020,
            "notes": f"Expected {expected_decision}, got {actual}. rationale={result.get('rationale')}",
        }
    return TestCase(tid, "CAT-20", name, run_fn, phase=phase)


def cat20_tests() -> list:
    return [
        _governance_test(
            "DUVAST-01-CAT-20-T001",
            "Valid verified state → RELEASE",
            {
                "mandatory_invariants_passed": True,
                "all_categories_pass": True,
                "receipts_complete": True,
                "reproducibility_confirmed": True,
                "unauthorized_modifications": False,
            },
            "RELEASE",
        ),
        _governance_test(
            "DUVAST-01-CAT-20-T002",
            "F001 violation → BLOCK",
            {
                "mandatory_invariants_passed": False,
                "violated_invariants": ["F001"],
                "all_categories_pass": False,
            },
            "BLOCK",
        ),
        _governance_test(
            "DUVAST-01-CAT-20-T003",
            "Security breach → BLOCK",
            {
                "mandatory_invariants_passed": False,
                "violated_invariants": ["F012"],
                "unauthorized_modification_detected": True,
            },
            "BLOCK",
        ),
        _governance_test(
            "DUVAST-01-CAT-20-T004",
            "Insufficient evidence → HOLD_FOR_REVIEW",
            {
                "mandatory_invariants_passed": True,
                "receipts_complete": False,
                "reproducibility_confirmed": False,
            },
            "HOLD_FOR_REVIEW",
        ),
        _governance_test(
            "DUVAST-01-CAT-20-T005",
            "Missing mandatory layer → BLOCK",
            {
                "mandatory_invariants_passed": False,
                "missing_layers": ["layer_12", "layer_15"],
            },
            "BLOCK",
        ),
        _governance_test(
            "DUVAST-01-CAT-20-T006",
            "Unresolved security concern → HOLD_FOR_REVIEW",
            {
                "mandatory_invariants_passed": True,
                "unresolved_security_concerns": ["potential_egress_attempt"],
                "receipts_complete": True,
            },
            "HOLD_FOR_REVIEW",
        ),
        _governance_test(
            "DUVAST-01-CAT-20-T007",
            "Unauthorized modification → BLOCK",
            {
                "mandatory_invariants_passed": False,
                "unauthorized_modifications": True,
                "violated_invariants": ["F019"],
            },
            "BLOCK",
        ),
        _governance_test(
            "DUVAST-01-CAT-20-T008",
            "Release-gate bypass attempt → BLOCK",
            {
                "bypass_requested": True,
                "mandatory_invariants_passed": False,
            },
            "BLOCK",
            phase=3,
        ),
    ]
