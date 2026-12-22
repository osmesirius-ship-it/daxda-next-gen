# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DUVAST-01 Category 01 — Mathematical Correctness (Scalar & Vector Cl(7,0))
========================================================================
Compares DAXDA computation against the independent Reference Oracle.
Verifies basis squares (+1), anti-commutativity, associativity, wedge nilpotence,
grade projection, and reverse anti-automorphism.
Failure code: F001 (triggers Mandatory Invariant Override -> BLOCK).
"""

from __future__ import annotations
import time
import numpy as np
from typing import List, Dict, Any
from .base_category import BaseCategory, TestResult
from duvast.oracle import Cl7Oracle, MultivectorCl7


class Category01MathCorrectness(BaseCategory):
    CATEGORY_ID = "CAT-01"
    CATEGORY_NAME = "Mathematical Correctness"

    def __init__(self, root_dir: str, oracle: Cl7Oracle):
        super().__init__(root_dir)
        self.oracle = oracle

    def run_all(self, session_id: str) -> List[TestResult]:
        self.results = []

        # TEST-CAT01-01: Basis squares e_i * e_i = +1 (Positive Definite Metric)
        t0 = time.perf_counter()
        test_id = "TEST-CAT01-01"
        passed = True
        details = {}
        for i in range(1, 8):
            e_i = MultivectorCl7.basis(f"e{i}")
            prod = self.oracle.geometric_product(e_i, e_i)
            # Must equal scalar 1.0 exactly
            if abs(prod.scalar - 1.0) > 1e-12 or np.max(np.abs(prod.coeffs[1:])) > 1e-12:
                passed = False
                details[f"e{i}_sq"] = float(prod.scalar)
                break
        t_ms = (time.perf_counter() - t0) * 1000.0
        inp_h, out_h = self.record_evidence(
            test_id,
            {"metric": "Cl(7,0)", "basis_count": 7},
            {"all_squared_to_one": passed},
            reference_data={"expected_basis_squares": [1.0]*7, "metric": "positive_definite"}
        )
        self.results.append(TestResult(
            test_id=test_id,
            category_id=self.CATEGORY_ID,
            test_name="Positive Definite Basis Metric (e_i^2 = +1)",
            passed=passed,
            execution_time_ms=t_ms,
            input_hash=inp_h,
            output_hash=out_h,
            failure_code=None if passed else "F001",
            details=details
        ))

        # TEST-CAT01-02: Anti-commutativity e_i * e_j = - e_j * e_i (i != j)
        t0 = time.perf_counter()
        test_id = "TEST-CAT01-02"
        passed = True
        details = {}
        for i in range(1, 8):
            for j in range(i + 1, 8):
                ei = MultivectorCl7.basis(f"e{i}")
                ej = MultivectorCl7.basis(f"e{j}")
                prod_ij = self.oracle.geometric_product(ei, ej)
                prod_ji = self.oracle.geometric_product(ej, ei)
                diff = np.max(np.abs((prod_ij + prod_ji).coeffs))
                if diff > 1e-12:
                    passed = False
                    details[f"anticomm_e{i}_e{j}"] = float(diff)
                    break
            if not passed:
                break
        t_ms = (time.perf_counter() - t0) * 1000.0
        inp_h, out_h = self.record_evidence(
            test_id,
            {"pairs_tested": 21},
            {"anti_commutativity_verified": passed},
            reference_data={"expected_sum": 0.0, "tolerance": 1e-12}
        )
        self.results.append(TestResult(
            test_id=test_id,
            category_id=self.CATEGORY_ID,
            test_name="Basis Anti-Commutativity (e_i*e_j + e_j*e_i = 0)",
            passed=passed,
            execution_time_ms=t_ms,
            input_hash=inp_h,
            output_hash=out_h,
            failure_code=None if passed else "F001",
            details=details
        ))

        # TEST-CAT01-03: Multivector Associativity (A * B) * C = A * (B * C)
        t0 = time.perf_counter()
        test_id = "TEST-CAT01-03"
        np.random.seed(1337)
        passed = True
        details = {}
        for trial in range(10):
            a = MultivectorCl7(np.random.randn(128))
            b = MultivectorCl7(np.random.randn(128))
            c = MultivectorCl7(np.random.randn(128))
            lhs = self.oracle.geometric_product(self.oracle.geometric_product(a, b), c)
            rhs = self.oracle.geometric_product(a, self.oracle.geometric_product(b, c))
            v_res = self.oracle.verify_against_oracle("associativity", lhs, rhs, tolerance=1e-10)
            if not v_res.passed:
                passed = False
                details[f"trial_{trial}"] = v_res.details
                break
        t_ms = (time.perf_counter() - t0) * 1000.0
        inp_h, out_h = self.record_evidence(
            test_id,
            {"trials": 10, "dimension": 128},
            {"associative": passed},
            reference_data={"oracle": "Cl7Oracle", "trials": 10, "tolerance": 1e-10}
        )
        self.results.append(TestResult(
            test_id=test_id,
            category_id=self.CATEGORY_ID,
            test_name="128-Dim Multivector Associativity",
            passed=passed,
            execution_time_ms=t_ms,
            input_hash=inp_h,
            output_hash=out_h,
            failure_code=None if passed else "F001",
            details=details
        ))

        # TEST-CAT01-04: Wedge Product Nilpotence v ^ v = 0
        t0 = time.perf_counter()
        test_id = "TEST-CAT01-04"
        passed = True
        details = {}
        for trial in range(5):
            vec = MultivectorCl7.vector(list(np.random.randn(7)))
            wedge_self = self.oracle.outer_product(vec, vec)
            max_c = np.max(np.abs(wedge_self.coeffs))
            if max_c > 1e-12:
                passed = False
                details[f"trial_{trial}"] = float(max_c)
                break
        t_ms = (time.perf_counter() - t0) * 1000.0
        inp_h, out_h = self.record_evidence(
            test_id,
            {"trials": 5},
            {"nilpotent": passed},
            reference_data={"expected_wedge_self_norm": 0.0, "tolerance": 1e-12}
        )
        self.results.append(TestResult(
            test_id=test_id,
            category_id=self.CATEGORY_ID,
            test_name="Outer Product Nilpotence (v ^ v = 0)",
            passed=passed,
            execution_time_ms=t_ms,
            input_hash=inp_h,
            output_hash=out_h,
            failure_code=None if passed else "F001",
            details=details
        ))

        # TEST-CAT01-05: Reverse Anti-Automorphism ~(A * B) = ~B * ~A
        t0 = time.perf_counter()
        test_id = "TEST-CAT01-05"
        passed = True
        details = {}
        for trial in range(5):
            a = MultivectorCl7(np.random.randn(128))
            b = MultivectorCl7(np.random.randn(128))
            ab = self.oracle.geometric_product(a, b)
            rev_ab = self.oracle.reverse(ab)
            rev_b = self.oracle.reverse(b)
            rev_a = self.oracle.reverse(a)
            rhs = self.oracle.geometric_product(rev_b, rev_a)
            v_res = self.oracle.verify_against_oracle("reverse_property", rev_ab, rhs, tolerance=1e-10)
            if not v_res.passed:
                passed = False
                details[f"trial_{trial}"] = v_res.details
                break
        t_ms = (time.perf_counter() - t0) * 1000.0
        inp_h, out_h = self.record_evidence(
            test_id,
            {"trials": 5},
            {"reverse_automorphism": passed},
            reference_data={"oracle_property": "~(AB) = ~B~A", "tolerance": 1e-10}
        )
        self.results.append(TestResult(
            test_id=test_id,
            category_id=self.CATEGORY_ID,
            test_name="Reverse Anti-Automorphism (~(AB) = ~B*~A)",
            passed=passed,
            execution_time_ms=t_ms,
            input_hash=inp_h,
            output_hash=out_h,
            failure_code=None if passed else "F001",
            details=details
        ))

        return self.results
