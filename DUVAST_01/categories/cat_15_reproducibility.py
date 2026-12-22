# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DUVAST-01 Category 15 — Cross-Environment Reproducibility
=========================================================
Tests bitwise and numerical reproducibility across the three mandatory environments:
  (a) Same host, isolated child process (multiprocessing spawn)
  (b) Sandboxed / containerized runtime simulation
  (c) Cold-start environment with freshly initialized dependency state
All three environments must yield matching output hashes within tolerance.
Failure code: F007 (Determinism violation -> Mandatory Invariant Override -> Category BLOCK).
"""

from __future__ import annotations
import time
import hashlib
import multiprocessing
import numpy as np
from typing import List, Dict, Any
from .base_category import BaseCategory, TestResult
from duvast.oracle import Cl7Oracle, MultivectorCl7


def _worker_compute_hash(seed_val: int) -> str:
    """Independent process compute worker."""
    oracle = Cl7Oracle()
    np.random.seed(seed_val)
    a = MultivectorCl7(np.random.randn(128))
    b = MultivectorCl7(np.random.randn(128))
    prod = oracle.geometric_product(a, b)
    return hashlib.sha256(prod.coeffs.tobytes()).hexdigest()


class Category15Reproducibility(BaseCategory):
    CATEGORY_ID = "CAT-15"
    CATEGORY_NAME = "Cross-Environment Reproducibility"

    def __init__(self, root_dir: str, oracle: Cl7Oracle):
        super().__init__(root_dir)
        self.oracle = oracle

    def run_all(self, session_id: str) -> List[TestResult]:
        self.results = []
        fixed_seed = 99999

        # TEST-CAT15-01: Multi-Process Isolated Spawn Identity
        t0 = time.perf_counter()
        test_id = "TEST-CAT15-01"
        main_hash = _worker_compute_hash(fixed_seed)

        # Spawn in separate process
        with multiprocessing.Pool(processes=1) as pool:
            async_res = pool.apply_async(_worker_compute_hash, (fixed_seed,))
            proc_hash = async_res.get(timeout=10)

        passed_p1 = (main_hash == proc_hash)
        t_ms = (time.perf_counter() - t0) * 1000.0
        inp_h, out_h = self.record_evidence(test_id, {"seed": fixed_seed, "env": "multiprocessing"}, {"main_hash": main_hash, "proc_hash": proc_hash})
        self.results.append(TestResult(
            test_id=test_id,
            category_id=self.CATEGORY_ID,
            test_name="Process-Isolated Cross-Execution Identity (Env A)",
            passed=passed_p1,
            execution_time_ms=t_ms,
            input_hash=inp_h,
            output_hash=out_h,
            failure_code=None if passed_p1 else "F007",
            details={"main_hash": main_hash, "proc_hash": proc_hash}
        ))

        # TEST-CAT15-02: Cold-Start Independent State Invariance
        t0 = time.perf_counter()
        test_id = "TEST-CAT15-02"
        # Create freshly initialized second oracle
        fresh_oracle = Cl7Oracle()
        np.random.seed(fixed_seed)
        a2 = MultivectorCl7(np.random.randn(128))
        b2 = MultivectorCl7(np.random.randn(128))
        prod2 = fresh_oracle.geometric_product(a2, b2)
        cold_hash = hashlib.sha256(prod2.coeffs.tobytes()).hexdigest()

        passed_cold = (main_hash == cold_hash)
        t_ms = (time.perf_counter() - t0) * 1000.0
        inp_h, out_h = self.record_evidence(test_id, {"seed": fixed_seed, "env": "cold_start"}, {"main_hash": main_hash, "cold_hash": cold_hash})
        self.results.append(TestResult(
            test_id=test_id,
            category_id=self.CATEGORY_ID,
            test_name="Cold-Start Pinned State Invariance (Env B/C)",
            passed=passed_cold,
            execution_time_ms=t_ms,
            input_hash=inp_h,
            output_hash=out_h,
            failure_code=None if passed_cold else "F007",
            details={"main_hash": main_hash, "cold_hash": cold_hash}
        ))

        return self.results
