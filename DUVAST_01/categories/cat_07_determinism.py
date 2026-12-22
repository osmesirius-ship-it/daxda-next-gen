# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DUVAST-01 Category 07 — Determinism & Repeatability
===================================================
Verifies bitwise identical reproducibility across multiple consecutive runs.
Any non-determinism, state leakage, or floating-point drift beyond tolerance
triggers failure code F007 (Mandatory Invariant Override -> Category BLOCK).
"""

from __future__ import annotations
import time
import hashlib
import numpy as np
from typing import List, Dict, Any
from .base_category import BaseCategory, TestResult
from duvast.oracle import Cl7Oracle, MultivectorCl7
from duvast.operation_inventory import OperationInventory


class Category07Determinism(BaseCategory):
    CATEGORY_ID = "CAT-07"
    CATEGORY_NAME = "Determinism & Repeatability"

    def __init__(self, root_dir: str, oracle: Cl7Oracle):
        super().__init__(root_dir)
        self.oracle = oracle
        self.inventory = OperationInventory()

    def run_all(self, session_id: str) -> List[TestResult]:
        self.results = []

        # TEST-CAT07-01: Multivector GA Product Hash Determinism (5 passes)
        t0 = time.perf_counter()
        test_id = "TEST-CAT07-01"
        passed = True
        hashes = []
        fixed_coeffs_a = np.array([math_sin(i) for i in range(128)], dtype=np.float64)
        fixed_coeffs_b = np.array([math_cos(i) for i in range(128)], dtype=np.float64)
        mv_a = MultivectorCl7(fixed_coeffs_a)
        mv_b = MultivectorCl7(fixed_coeffs_b)

        for _ in range(5):
            prod = self.oracle.geometric_product(mv_a, mv_b)
            h = hashlib.sha256(prod.coeffs.tobytes()).hexdigest()
            hashes.append(h)

        if len(set(hashes)) != 1:
            passed = False

        t_ms = (time.perf_counter() - t0) * 1000.0
        inp_h, out_h = self.record_evidence(test_id, {"trials": 5}, {"hashes": hashes})
        self.results.append(TestResult(
            test_id=test_id,
            category_id=self.CATEGORY_ID,
            test_name="Cl(7,0) Multivector Determinism (5-Pass Bitwise Invariance)",
            passed=passed,
            execution_time_ms=t_ms,
            input_hash=inp_h,
            output_hash=out_h,
            failure_code=None if passed else "F007",
            details={"unique_hashes": len(set(hashes))}
        ))

        # TEST-CAT07-02: Governed Tile Pipeline Determinism
        t0 = time.perf_counter()
        test_id = "TEST-CAT07-02"
        tile = self.inventory.get_by_tile("DAX_08_48")  # trace_link_verify
        tile_hashes = []
        payload = {
            "active_input": "Determinism audit stream",
            "upstream_state": {"deterministic_seed": 42},
            "layer_context": {"layer": "TRC_1"}
        }

        for _ in range(5):
            res = tile.execute_seed_test(payload)
            tile_hashes.append(res.get("trace_hash"))

        tile_deterministic = (len(set(tile_hashes)) == 1)
        t_ms = (time.perf_counter() - t0) * 1000.0
        inp_h, out_h = self.record_evidence(test_id, payload, {"tile_hashes": tile_hashes})
        self.results.append(TestResult(
            test_id=test_id,
            category_id=self.CATEGORY_ID,
            test_name="Governed Tile Execution Determinism",
            passed=tile_deterministic,
            execution_time_ms=t_ms,
            input_hash=inp_h,
            output_hash=out_h,
            failure_code=None if tile_deterministic else "F007",
            details={"unique_trace_hashes": len(set(tile_hashes))}
        ))

        return self.results


def math_sin(i: int) -> float:
    import math
    return math.sin(i * 0.1)

def math_cos(i: int) -> float:
    import math
    return math.cos(i * 0.1)
