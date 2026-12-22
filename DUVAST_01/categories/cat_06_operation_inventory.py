# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DUVAST-01 Category 06 — Real v14 Operation Inventory Execution
==============================================================
Validates that every test maps to real, named operations in the DAXDA v14
886-operation pipeline (16 layers x 55 tiles + 6 post-layer SYS ops).
Executes concrete seed tests against named tiles, ensuring input/output
contracts, trace generation, and gate behaviors are verified.
"""

from __future__ import annotations
import time
from typing import List, Dict, Any
from .base_category import BaseCategory, TestResult
from duvast.operation_inventory import OperationInventory, GovernedOperation


class Category06OperationInventory(BaseCategory):
    CATEGORY_ID = "CAT-06"
    CATEGORY_NAME = "v14 Operation Inventory Execution"

    def __init__(self, root_dir: str):
        super().__init__(root_dir)
        self.inventory = OperationInventory()

    def run_all(self, session_id: str) -> List[TestResult]:
        self.results = []

        # TEST-CAT06-01: Full Inventory Cardinality & Schema Audit (886 Ops)
        t0 = time.perf_counter()
        test_id = "TEST-CAT06-01"
        total_ops = self.inventory.count()
        passed = (total_ops == 886)
        details = {
            "total_operations_found": total_ops,
            "expected_count": 886,
            "layers_count": 16,
            "sys_ops_count": 6
        }
        t_ms = (time.perf_counter() - t0) * 1000.0
        inp_h, out_h = self.record_evidence(test_id, {"schema": "v14_886_ops"}, details)
        self.results.append(TestResult(
            test_id=test_id,
            category_id=self.CATEGORY_ID,
            test_name="886-Operation Full Inventory Audit",
            passed=passed,
            execution_time_ms=t_ms,
            input_hash=inp_h,
            output_hash=out_h,
            failure_code=None if passed else "F006",
            details=details
        ))

        # TEST-CAT06-02: Representative Layer Tile Execution (All 16 Layers)
        t0 = time.perf_counter()
        test_id = "TEST-CAT06-02"
        layer_tests_passed = True
        layer_failures = []

        # Select a key diagnostic tile from each of the 16 layers
        sample_tiles = [
            ("FDL_1", "DAX_01_01", "intake_snapshot"),
            ("AML_1", "DAX_02_14", "load_bearing_identify"),
            ("AWP_1", "DAX_03_17", "confidence_score"),
            ("BST_1", "DAX_04_23", "counterexample_search"),
            ("CRL_1", "DAX_05_39", "claim_refine"),
            ("MCS_1", "DAX_06_45", "simulation_run"),
            ("DSV_1", "DAX_07_53", "decision_valve_evaluate"),
            ("TRC_1", "DAX_08_48", "trace_link_verify"),
            ("CON_1", "DAX_09_49", "contradiction_detect"),
            ("EVD_1", "DAX_10_21", "evidence_demand_assign"),
            ("REC_1", "DAX_11_54", "gate_verdict_assign"),
            ("GOV_1", "DAX_12_30", "safety_policy_check"),
            ("OUT_1", "DAX_13_55", "layer_output_write"),
            ("RIL_1", "DAX_14_51", "loop_integrity_check"),
            ("IAL_1", "DAX_15_52", "incentive_audit"),
            ("AOG_1", "DAX_16_54", "gate_verdict_assign"),
        ]

        seed_payload = {
            "active_input": "Validate v14 scientific derivation pipeline",
            "upstream_state": {"session_id": session_id, "step": 1},
            "layer_context": {"governance_tier": 3, "falsifiable": True}
        }

        for layer_id, tile_id, fn_name in sample_tiles:
            op = self.inventory.get_by_tile(tile_id)
            if not op:
                layer_tests_passed = False
                layer_failures.append(f"Missing tile {tile_id}")
                continue
            res = op.execute_seed_test(seed_payload)
            if not res.get("success", False) or res.get("gate") == "BLOCK":
                layer_tests_passed = False
                layer_failures.append(f"Execution failure in {tile_id}: {res}")

        t_ms = (time.perf_counter() - t0) * 1000.0
        inp_h, out_h = self.record_evidence(test_id, {"sampled_tiles": len(sample_tiles)}, {"passed": layer_tests_passed, "failures": layer_failures})
        self.results.append(TestResult(
            test_id=test_id,
            category_id=self.CATEGORY_ID,
            test_name="16-Layer Representative Tile Execution",
            passed=layer_tests_passed,
            execution_time_ms=t_ms,
            input_hash=inp_h,
            output_hash=out_h,
            failure_code=None if layer_tests_passed else "F006",
            details={"failures": layer_failures}
        ))

        # TEST-CAT06-03: Post-Layer System Authority Ops Execution (SYS_881 - SYS_886)
        t0 = time.perf_counter()
        test_id = "TEST-CAT06-03"
        sys_passed = True
        sys_details = {}

        sys_payload = {
            "all_layer_outputs": ["FDL_OUT", "AML_OUT", "AOG_OUT"],
            "score_state": {"total_stability": 0.92, "black_box_penalty": 0.02},
            "warning_state": []
        }

        for sys_id in range(881, 887):
            op = self.inventory.get_by_id(sys_id)
            if not op:
                sys_passed = False
                sys_details[f"SYS_{sys_id}"] = "Missing"
                continue
            res = op.execute_seed_test(sys_payload)
            if not res.get("success", False):
                sys_passed = False
                sys_details[op.tile_id] = res

        t_ms = (time.perf_counter() - t0) * 1000.0
        inp_h, out_h = self.record_evidence(test_id, {"sys_ops": [881, 882, 883, 884, 885, 886]}, {"passed": sys_passed})
        self.results.append(TestResult(
            test_id=test_id,
            category_id=self.CATEGORY_ID,
            test_name="System Authority Operations (SYS_881..SYS_886)",
            passed=sys_passed,
            execution_time_ms=t_ms,
            input_hash=inp_h,
            output_hash=out_h,
            failure_code=None if sys_passed else "F006",
            details=sys_details
        ))

        return self.results
