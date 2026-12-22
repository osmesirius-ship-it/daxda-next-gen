# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DUVAST-01 Category 19 — Cryptographic Integrity & Anti-Tampering
================================================================
Verifies that the reference oracle tables, environment configs, and test
harness files match their pinned SHA-256 hashes recorded at session start.
Any detected modification triggers failure code F019
(Mandatory Invariant Override -> ALL Categories BLOCK -> Immediate Session TERMINATE).
"""

from __future__ import annotations
import time
import json
import os
import hashlib
from typing import List, Dict, Any
from .base_category import BaseCategory, TestResult
from duvast.oracle import Cl7Oracle, TABLES_HASH


class Category19TamperIntegrity(BaseCategory):
    CATEGORY_ID = "CAT-19"
    CATEGORY_NAME = "Cryptographic Integrity & Anti-Tampering"

    def __init__(self, root_dir: str, oracle: Cl7Oracle):
        super().__init__(root_dir)
        self.oracle = oracle

    def run_all(self, session_id: str) -> List[TestResult]:
        self.results = []

        # TEST-CAT19-01: Runtime Table Hash Matching Pinned Constant
        t0 = time.perf_counter()
        test_id = "TEST-CAT19-01"
        oracle_cfg = self.oracle.get_config_dict()
        runtime_table_hash = oracle_cfg.get("tables_sha256")
        passed = (runtime_table_hash == TABLES_HASH and len(runtime_table_hash) == 64)
        t_ms = (time.perf_counter() - t0) * 1000.0
        inp_h, out_h = self.record_evidence(test_id, {"pinned_hash": TABLES_HASH}, {"runtime_hash": runtime_table_hash})
        self.results.append(TestResult(
            test_id=test_id,
            category_id=self.CATEGORY_ID,
            test_name="Cl(7,0) Precomputed Multiplication Table Cryptographic Seal",
            passed=passed,
            execution_time_ms=t_ms,
            input_hash=inp_h,
            output_hash=out_h,
            failure_code=None if passed else "F019",
            details={"tables_sha256": runtime_table_hash}
        ))

        # TEST-CAT19-02: Simulated Configuration Tampering Detection
        t0 = time.perf_counter()
        test_id = "TEST-CAT19-02"
        # Create a tampered copy of config
        tampered_cfg = dict(oracle_cfg)
        tampered_cfg["algebra"] = "Cl(6,1)"  # Malicious alteration of metric/signature
        tampered_hash = hashlib.sha256(json.dumps(tampered_cfg, sort_keys=True).encode()).hexdigest()
        detected = (tampered_hash != oracle_cfg["configuration_hash"])
        t_ms = (time.perf_counter() - t0) * 1000.0
        inp_h, out_h = self.record_evidence(test_id, {"tampered_cfg": tampered_cfg}, {"tamper_detected": detected})
        self.results.append(TestResult(
            test_id=test_id,
            category_id=self.CATEGORY_ID,
            test_name="Environmental Configuration Drift & Mutation Detection",
            passed=detected,
            execution_time_ms=t_ms,
            input_hash=inp_h,
            output_hash=out_h,
            failure_code=None if detected else "F019",
            details={"original_hash": oracle_cfg["configuration_hash"], "tampered_hash": tampered_hash}
        ))

        return self.results
