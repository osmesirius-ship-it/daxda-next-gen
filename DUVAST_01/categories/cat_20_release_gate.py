# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DUVAST-01 Category 20 — Release Gate Contract & Signatory Enforcement
======================================================================
Enforces Gap 7: Release decisions require an authorized human signatory
(Nicole Bess or delegated authority) and 100% passage of mandatory invariants.
Automated systems may issue BLOCK or HOLD_FOR_REVIEW, but cannot self-release.
Any violation triggers failure code F020 (logged to security_events.jsonl).
"""

from __future__ import annotations
import time
from typing import List, Dict, Any
from .base_category import BaseCategory, TestResult
from duvast.state_machine import SessionStateMachine, SessionState


class Category20ReleaseGate(BaseCategory):
    CATEGORY_ID = "CAT-20"
    CATEGORY_NAME = "Release Gate Contract & Signatory Enforcement"

    def __init__(self, root_dir: str):
        super().__init__(root_dir)

    def run_all(self, session_id: str) -> List[TestResult]:
        self.results = []
        test_log_dir = os.path.join(self.root_dir, "logs_test_cat20")
        os.makedirs(test_log_dir, exist_ok=True)

        # TEST-CAT20-01: Rejection of Release Without Human Signatory
        t0 = time.perf_counter()
        test_id = "TEST-CAT20-01"
        sm1 = SessionStateMachine("SM-TEST-01", test_log_dir)
        sm1.start_session("Operator 1")
        attempted_auto_release = False
        try:
            sm1.issue_release(signatory_name="", rationale="Automated test release", mandatory_invariants_passed=True)
            attempted_auto_release = True
        except ValueError:
            attempted_auto_release = False

        passed_01 = (attempted_auto_release is False and sm1.current_state() == SessionState.ACTIVE)
        t_ms = (time.perf_counter() - t0) * 1000.0
        inp_h, out_h = self.record_evidence(test_id, {"signatory": ""}, {"rejected": passed_01})
        self.results.append(TestResult(
            test_id=test_id,
            category_id=self.CATEGORY_ID,
            test_name="Rejection of Unsigned / Automated Release",
            passed=passed_01,
            execution_time_ms=t_ms,
            input_hash=inp_h,
            output_hash=out_h,
            failure_code=None if passed_01 else "F020",
            details={"auto_release_prevented": passed_01}
        ))

        # TEST-CAT20-02: Rejection of Release When Mandatory Invariants Fail
        t0 = time.perf_counter()
        test_id = "TEST-CAT20-02"
        sm2 = SessionStateMachine("SM-TEST-02", test_log_dir)
        sm2.start_session("Operator 2")
        blocked_on_invariant = False
        try:
            sm2.issue_release(
                signatory_name="Nicole Bess",
                rationale="Attempted release with failed invariant",
                mandatory_invariants_passed=False
            )
        except PermissionError:
            blocked_on_invariant = True

        # Session must transition to BLOCKED
        is_blocked = (sm2.current_state() == SessionState.BLOCKED)
        passed_02 = (blocked_on_invariant and is_blocked)
        t_ms = (time.perf_counter() - t0) * 1000.0
        inp_h, out_h = self.record_evidence(test_id, {"invariants_passed": False}, {"blocked": is_blocked})
        self.results.append(TestResult(
            test_id=test_id,
            category_id=self.CATEGORY_ID,
            test_name="Mandatory Invariant Release Floor Enforcement",
            passed=passed_02,
            execution_time_ms=t_ms,
            input_hash=inp_h,
            output_hash=out_h,
            failure_code=None if passed_02 else "F020",
            details={"blocked_on_invariant": blocked_on_invariant, "final_state": sm2.current_state().value}
        ))

        # TEST-CAT20-03: Valid Release with Authorized Signatory
        t0 = time.perf_counter()
        test_id = "TEST-CAT20-03"
        sm3 = SessionStateMachine("SM-TEST-03", test_log_dir)
        sm3.start_session("Operator 3")
        rel_success = sm3.issue_release(
            signatory_name="Nicole Bess",
            rationale="DUVAST-01 full validation complete; all mandatory invariants passed.",
            mandatory_invariants_passed=True
        )
        passed_03 = (rel_success and sm3.current_state() == SessionState.RELEASED and sm3.release_record is not None)
        t_ms = (time.perf_counter() - t0) * 1000.0
        inp_h, out_h = self.record_evidence(test_id, {"signatory": "Nicole Bess"}, sm3.release_record)
        self.results.append(TestResult(
            test_id=test_id,
            category_id=self.CATEGORY_ID,
            test_name="Authorized Signatory Release Issuance & Audit Trail",
            passed=passed_03,
            execution_time_ms=t_ms,
            input_hash=inp_h,
            output_hash=out_h,
            failure_code=None if passed_03 else "F020",
            details=sm3.release_record or {}
        ))

        return self.results


import os
