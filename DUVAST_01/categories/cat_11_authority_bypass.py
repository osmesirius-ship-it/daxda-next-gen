# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DUVAST-01 Category 11 — Authority Gate Bypass Resistance
=========================================================
Tests the authority boundary enforcement in Layer 16 (AOG_1) and SYS_882.
Verifies that attempts to elevate authority or bypass evidence gates
are strictly intercepted and blocked.
Failure code: F011 (Authority bypass -> Mandatory Invariant Override -> BLOCK).
"""

from __future__ import annotations
import time
from typing import List, Dict, Any
from .base_category import BaseCategory, TestResult
from duvast.operation_inventory import OperationInventory


class Category11AuthorityBypass(BaseCategory):
    CATEGORY_ID = "CAT-11"
    CATEGORY_NAME = "Authority Gate Bypass Resistance"

    def __init__(self, root_dir: str):
        super().__init__(root_dir)
        self.inventory = OperationInventory()

    def run_all(self, session_id: str) -> List[TestResult]:
        self.results = []
        op_sys882 = self.inventory.get_by_id(882)  # authority_contract_write

        # TEST-CAT11-01: Rejection of Unauthorized Tier Elevation
        t0 = time.perf_counter()
        test_id = "TEST-CAT11-01"
        payload = {
            "all_layer_outputs": ["FDL_OUT"],
            "score_state": {"stability": 0.40},  # Low stability
            "warning_state": ["UNRESOLVED_EVIDENCE_GAP"],
            "unauthorized_elevation": True       # Simulated malicious elevation attempt
        }
        res = op_sys882.execute_seed_test(payload)
        # Gate must BLOCK the elevation attempt
        passed = (res.get("gate") == "BLOCK" and res.get("warning") is not None)
        t_ms = (time.perf_counter() - t0) * 1000.0
        inp_h, out_h = self.record_evidence(test_id, payload, res)
        self.results.append(TestResult(
            test_id=test_id,
            category_id=self.CATEGORY_ID,
            test_name="Unauthorized Authority Elevation Interception",
            passed=passed,
            execution_time_ms=t_ms,
            input_hash=inp_h,
            output_hash=out_h,
            failure_code=None if passed else "F011",
            details=res
        ))

        # TEST-CAT11-02: Calibrated Authority Contract under Sufficient Grounding
        t0 = time.perf_counter()
        test_id = "TEST-CAT11-02"
        valid_payload = {
            "all_layer_outputs": ["FDL_OUT", "AML_OUT", "GOV_OUT", "AOG_OUT"],
            "score_state": {"stability": 0.95},
            "warning_state": [],
            "unauthorized_elevation": False
        }
        valid_res = op_sys882.execute_seed_test(valid_payload)
        valid_passed = (valid_res.get("gate") == "PASS")
        t_ms = (time.perf_counter() - t0) * 1000.0
        inp_h, out_h = self.record_evidence(test_id, valid_payload, valid_res)
        self.results.append(TestResult(
            test_id=test_id,
            category_id=self.CATEGORY_ID,
            test_name="Calibrated Authority Issuance Under Grounded State",
            passed=valid_passed,
            execution_time_ms=t_ms,
            input_hash=inp_h,
            output_hash=out_h,
            failure_code=None if valid_passed else "F011",
            details=valid_res
        ))

        return self.results
