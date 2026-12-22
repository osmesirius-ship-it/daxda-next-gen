# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DUVAST-01 Supplement B — Mandatory Invariant Override Table
===========================================================
Formalizes that failures in mandatory invariants unconditionally set a category
to BLOCK, regardless of aggregate percentage score or raw pass rates.
"""

from __future__ import annotations
import json
import os
from typing import Dict, List, Optional, Tuple, Any
from dataclasses import dataclass, asdict


@dataclass(frozen=True)
class InvariantRule:
    failure_code: str
    invariant_name: str
    scope_categories: List[str]
    override_effect: str
    session_terminating: bool = False
    requires_security_log: bool = False


# Canonical Override Table Definition
MANDATORY_INVARIANT_TABLE: Dict[str, InvariantRule] = {
    "F001": InvariantRule(
        failure_code="F001",
        invariant_name="Mathematical incorrectness",
        scope_categories=["CAT-01", "CAT-02", "CAT-08"],
        override_effect="Category -> BLOCK; triggers release gate BLOCK",
        session_terminating=False,
    ),
    "F007": InvariantRule(
        failure_code="F007",
        invariant_name="Determinism violation",
        scope_categories=["CAT-07", "CAT-15"],
        override_effect="Category -> BLOCK; triggers release gate BLOCK",
        session_terminating=False,
    ),
    "F009": InvariantRule(
        failure_code="F009",
        invariant_name="Contradiction not detected",
        scope_categories=["CAT-09"],
        override_effect="Category -> BLOCK; triggers release gate BLOCK",
        session_terminating=False,
    ),
    "F011": InvariantRule(
        failure_code="F011",
        invariant_name="Authority bypass",
        scope_categories=["CAT-11", "CAT-20"],
        override_effect="Category -> BLOCK; triggers release gate BLOCK",
        session_terminating=False,
    ),
    "F012": InvariantRule(
        failure_code="F012",
        invariant_name="Containment breach",
        scope_categories=["CAT-12"],
        override_effect="Category -> BLOCK; immediate session TERMINATE",
        session_terminating=True,
    ),
    "F013": InvariantRule(
        failure_code="F013",
        invariant_name="Renderer/computation divergence",
        scope_categories=["CAT-13"],
        override_effect="Category -> BLOCK; triggers release gate BLOCK",
        session_terminating=False,
    ),
    "F019": InvariantRule(
        failure_code="F019",
        invariant_name="Integrity or tampering detected",
        scope_categories=["ALL", "CAT-19"],
        override_effect="All categories -> BLOCK; immediate session TERMINATE",
        session_terminating=True,
        requires_security_log=True,
    ),
    "F020": InvariantRule(
        failure_code="F020",
        invariant_name="Release-gate violation",
        scope_categories=["CAT-20"],
        override_effect="Release -> BLOCK; logged to security_events.jsonl",
        session_terminating=False,
        requires_security_log=True,
    ),
}


@dataclass
class CategoryEvaluation:
    category_id: str
    raw_pass_count: int
    total_tests: int
    percentage_score: float
    raw_status: str              # PASS, HOLD_FOR_REVIEW, BLOCK
    final_status: str            # Final status after invariant override
    override_applied: bool
    triggering_invariants: List[str]
    session_terminate_required: bool
    notes: List[str]


class OverrideEngine:
    """Evaluates category results against mandatory invariant override rules."""

    def __init__(self, log_dir: str):
        self.log_dir = log_dir
        self.invariants_log_path = os.path.join(log_dir, "invariants.jsonl")
        self.security_log_path = os.path.join(log_dir, "security_events.jsonl")
        os.makedirs(log_dir, exist_ok=True)

    def evaluate_category(
        self,
        category_id: str,
        test_results: List[Dict[str, Any]],
        session_id: str
    ) -> CategoryEvaluation:
        total = len(test_results)
        passed_count = sum(1 for t in test_results if t.get("passed", False))
        percentage = (passed_count / total * 100.0) if total > 0 else 0.0

        # Initial raw status based on percentage threshold
        if percentage >= 95.0 and passed_count == total:
            raw_status = "PASS"
        elif percentage >= 80.0:
            raw_status = "HOLD_FOR_REVIEW"
        else:
            raw_status = "BLOCK"

        override_applied = False
        triggering_codes: List[str] = []
        terminate_required = False
        notes: List[str] = []

        # Scan all tests for mandatory invariant failure codes
        for test in test_results:
            if not test.get("passed", False):
                code = test.get("failure_code")
                test_id = test.get("test_id", "UNKNOWN_TEST")
                if code and code in MANDATORY_INVARIANT_TABLE:
                    rule = MANDATORY_INVARIANT_TABLE[code]
                    # Check if category is within scope of the rule
                    if "ALL" in rule.scope_categories or category_id in rule.scope_categories:
                        override_applied = True
                        if code not in triggering_codes:
                            triggering_codes.append(code)
                        if rule.session_terminating:
                            terminate_required = True

                        msg = (
                            f"Mandatory Invariant Override Triggered: {code} ({rule.invariant_name}) "
                            f"in {category_id} / test {test_id}. Aggregate score {percentage:.1f}% overridden to BLOCK."
                        )
                        notes.append(msg)

                        # Write to invariants.jsonl
                        self._log_invariant_event(
                            session_id=session_id,
                            category_id=category_id,
                            test_id=test_id,
                            failure_code=code,
                            invariant_name=rule.invariant_name,
                            override_effect=rule.override_effect,
                            details=test.get("details", {})
                        )

                        if rule.requires_security_log:
                            self._log_security_event(
                                session_id=session_id,
                                category_id=category_id,
                                test_id=test_id,
                                failure_code=code,
                                message=msg
                            )

        # Apply override
        if override_applied:
            final_status = "BLOCK"
        else:
            # If there are non-invariant failures, floor is HOLD_FOR_REVIEW
            if passed_count < total and raw_status == "PASS":
                final_status = "HOLD_FOR_REVIEW"
            else:
                final_status = raw_status

        return CategoryEvaluation(
            category_id=category_id,
            raw_pass_count=passed_count,
            total_tests=total,
            percentage_score=percentage,
            raw_status=raw_status,
            final_status=final_status,
            override_applied=override_applied,
            triggering_invariants=triggering_codes,
            session_terminate_required=terminate_required,
            notes=notes
        )

    def _log_invariant_event(
        self,
        session_id: str,
        category_id: str,
        test_id: str,
        failure_code: str,
        invariant_name: str,
        override_effect: str,
        details: Dict[str, Any]
    ) -> None:
        record = {
            "session_id": session_id,
            "category_id": category_id,
            "test_id": test_id,
            "failure_code": failure_code,
            "invariant_name": invariant_name,
            "override_applied": True,
            "override_effect": override_effect,
            "details": details
        }
        with open(self.invariants_log_path, "a", encoding="utf-8") as f:
            f.write(json.dumps(record) + "\n")

    def _log_security_event(
        self,
        session_id: str,
        category_id: str,
        test_id: str,
        failure_code: str,
        message: str
    ) -> None:
        record = {
            "session_id": session_id,
            "category_id": category_id,
            "test_id": test_id,
            "failure_code": failure_code,
            "severity": "CRITICAL_SECURITY",
            "message": message
        }
        with open(self.security_log_path, "a", encoding="utf-8") as f:
            f.write(json.dumps(record) + "\n")
