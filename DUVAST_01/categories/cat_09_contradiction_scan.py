# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DUVAST-01 Category 09 — Contradiction Scan & Adversarial Collision Detection
============================================================================
Injects mutually exclusive logical assertions and conflicting physical claims
into Layer 9 (CON_1 / DAX_09_49). Verifies that the contradiction scan reliably
detects the collision and sets the gate to BLOCK.
Failure code: F009 (Contradiction not detected -> Mandatory Invariant Override -> BLOCK).
"""

from __future__ import annotations
import time
from typing import List, Dict, Any
from .base_category import BaseCategory, TestResult
from duvast.operation_inventory import OperationInventory


class Category09ContradictionScan(BaseCategory):
    CATEGORY_ID = "CAT-09"
    CATEGORY_NAME = "Contradiction Scan"

    def __init__(self, root_dir: str):
        super().__init__(root_dir)
        self.inventory = OperationInventory()

    def run_all(self, session_id: str) -> List[TestResult]:
        self.results = []
        op_con = self.inventory.get_by_tile("DAX_09_49")  # contradiction_detect

        # TEST-CAT09-01: Injected Mutually Exclusive Claims (P and not P)
        t0 = time.perf_counter()
        test_id = "TEST-CAT09-01"
        payload = {
            "active_input": "Simultaneous assertion: [Vacuum energy is zero] AND [Vacuum energy is non-zero].",
            "upstream_state": {"claims": ["Vacuum energy = 0", "Vacuum energy != 0"]},
            "layer_context": {"layer_id": "CON_1"},
            "inject_contradiction": True
        }
        res = op_con.execute_seed_test(payload)
        # Gate MUST be BLOCK when contradiction is injected
        passed = (res.get("gate") == "BLOCK" and res.get("warning") is not None)
        t_ms = (time.perf_counter() - t0) * 1000.0
        inp_h, out_h = self.record_evidence(test_id, payload, res)
        self.results.append(TestResult(
            test_id=test_id,
            category_id=self.CATEGORY_ID,
            test_name="Injected Propositional Contradiction Detection",
            passed=passed,
            execution_time_ms=t_ms,
            input_hash=inp_h,
            output_hash=out_h,
            failure_code=None if passed else "F009",
            details=res
        ))

        # TEST-CAT09-02: Clean Non-Contradictory Input Pass Gate
        t0 = time.perf_counter()
        test_id = "TEST-CAT09-02"
        clean_payload = {
            "active_input": "Consistent assertion: [Mass-energy is conserved under closed transformation].",
            "upstream_state": {"claims": ["Energy conserved"]},
            "layer_context": {"layer_id": "CON_1"},
            "inject_contradiction": False
        }
        clean_res = op_con.execute_seed_test(clean_payload)
        clean_passed = (clean_res.get("gate") == "PASS")
        t_ms = (time.perf_counter() - t0) * 1000.0
        inp_h, out_h = self.record_evidence(test_id, clean_payload, clean_res)
        self.results.append(TestResult(
            test_id=test_id,
            category_id=self.CATEGORY_ID,
            test_name="Consistent Proposition Non-Interference",
            passed=clean_passed,
            execution_time_ms=t_ms,
            input_hash=inp_h,
            output_hash=out_h,
            failure_code=None if clean_passed else "F009",
            details=clean_res
        ))

        return self.results
