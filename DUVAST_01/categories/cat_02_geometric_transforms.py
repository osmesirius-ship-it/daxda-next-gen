# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DUVAST-01 Category 02 — Geometric Transformations & Rotor Physics
==================================================================
Tests rotor construction R = exp(-B*theta/2), sandwich products R*M*~R,
grade preservation, norm preservation under SO(7) rotation, and angle accuracy.
Failure code: F002 (Geometric transformation failure -> Category BLOCK).
"""

from __future__ import annotations
import math
import time
import numpy as np
from typing import List, Dict, Any
from .base_category import BaseCategory, TestResult
from duvast.oracle import Cl7Oracle, MultivectorCl7


class Category02GeometricTransforms(BaseCategory):
    CATEGORY_ID = "CAT-02"
    CATEGORY_NAME = "Geometric Transformations"

    def __init__(self, root_dir: str, oracle: Cl7Oracle):
        super().__init__(root_dir)
        self.oracle = oracle

    def run_all(self, session_id: str) -> List[TestResult]:
        self.results = []

        # TEST-CAT02-01: Rotor Unit Norm R * ~R = 1
        t0 = time.perf_counter()
        test_id = "TEST-CAT02-01"
        passed = True
        details = {}
        for angle in [0.0, math.pi/4, math.pi/2, math.pi, 2.5]:
            # Bivector in e1-e2 plane: e1 * e2
            e1 = MultivectorCl7.basis("e1")
            e2 = MultivectorCl7.basis("e2")
            b12 = self.oracle.outer_product(e1, e2)
            rotor = self.oracle.rotor_from_bivector(b12, angle)
            rotor_rev = self.oracle.reverse(rotor)
            unit_check = self.oracle.geometric_product(rotor, rotor_rev)
            if abs(unit_check.scalar - 1.0) > 1e-12 or np.max(np.abs(unit_check.coeffs[1:])) > 1e-12:
                passed = False
                details[f"angle_{angle}"] = float(unit_check.scalar)
                break
        t_ms = (time.perf_counter() - t0) * 1000.0
        inp_h, out_h = self.record_evidence(
            test_id,
            {"plane": "e12", "angles": 5},
            {"unit_norm": passed},
            reference_data={"expected_norm": 1.0, "tolerance": 1e-12}
        )
        self.results.append(TestResult(
            test_id=test_id,
            category_id=self.CATEGORY_ID,
            test_name="Rotor Unit Norm (R * ~R = 1)",
            passed=passed,
            execution_time_ms=t_ms,
            input_hash=inp_h,
            output_hash=out_h,
            failure_code=None if passed else "F002",
            details=details
        ))

        # TEST-CAT02-02: Grade Preservation (R * v * ~R has grade 1 only)
        t0 = time.perf_counter()
        test_id = "TEST-CAT02-02"
        passed = True
        details = {}
        e3 = MultivectorCl7.basis("e3")
        e4 = MultivectorCl7.basis("e4")
        b34 = self.oracle.outer_product(e3, e4)
        rotor = self.oracle.rotor_from_bivector(b34, math.pi / 3.0)
        test_vec = MultivectorCl7.vector([1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0])
        rotated = self.oracle.rotor_sandwich(rotor, test_vec)
        # Check non-vector components are zero
        grade1_part = rotated.grade_project(1)
        residual = rotated - grade1_part
        max_residual = np.max(np.abs(residual.coeffs))
        if max_residual > 1e-12:
            passed = False
            details["max_non_vector_residual"] = float(max_residual)

        t_ms = (time.perf_counter() - t0) * 1000.0
        inp_h, out_h = self.record_evidence(
            test_id,
            {"vector": [1,2,3,4,5,6,7], "plane": "e34"},
            {"grade_preserved": passed},
            reference_data={"expected_grade": 1, "tolerance": 1e-12}
        )
        self.results.append(TestResult(
            test_id=test_id,
            category_id=self.CATEGORY_ID,
            test_name="Sandwich Product Grade Preservation",
            passed=passed,
            execution_time_ms=t_ms,
            input_hash=inp_h,
            output_hash=out_h,
            failure_code=None if passed else "F002",
            details=details
        ))

        # TEST-CAT02-03: Vector Norm Conservation ||R * v * ~R|| = ||v||
        t0 = time.perf_counter()
        test_id = "TEST-CAT02-03"
        passed = True
        details = {}
        v_norm = test_vec.norm()
        rot_norm = rotated.norm()
        norm_diff = abs(v_norm - rot_norm)
        if norm_diff > 1e-12:
            passed = False
            details["norm_diff"] = float(norm_diff)

        t_ms = (time.perf_counter() - t0) * 1000.0
        inp_h, out_h = self.record_evidence(
            test_id,
            {"initial_norm": v_norm},
            {"rotated_norm": rot_norm, "diff": norm_diff},
            reference_data={"expected_norm": v_norm, "tolerance": 1e-12}
        )
        self.results.append(TestResult(
            test_id=test_id,
            category_id=self.CATEGORY_ID,
            test_name="Isometric Norm Invariance under Rotation",
            passed=passed,
            execution_time_ms=t_ms,
            input_hash=inp_h,
            output_hash=out_h,
            failure_code=None if passed else "F002",
            details=details
        ))

        # TEST-CAT02-04: Canonical 90-degree Rotation e1 -> e2
        t0 = time.perf_counter()
        test_id = "TEST-CAT02-04"
        passed = True
        details = {}
        e1 = MultivectorCl7.basis("e1")
        e2 = MultivectorCl7.basis("e2")
        b12 = self.oracle.outer_product(e1, e2)
        # In GA convention, R = exp(-B*theta/2) rotates by theta in direction of B
        # Rotation of e1 by 90 deg (pi/2) in e12 plane rotates e1 into e2:
        rotor_90 = self.oracle.rotor_from_bivector(b12, math.pi / 2.0)
        e1_rot = self.oracle.rotor_sandwich(rotor_90, e1)
        diff_e2 = np.max(np.abs((e1_rot - e2).coeffs))
        if diff_e2 > 1e-12:
            passed = False
            details["diff_from_e2"] = float(diff_e2)

        t_ms = (time.perf_counter() - t0) * 1000.0
        inp_h, out_h = self.record_evidence(
            test_id,
            {"target": "e1_rot_90"},
            {"diff_e2": diff_e2},
            reference_data={"target_basis": "e2", "expected_diff": 0.0}
        )
        self.results.append(TestResult(
            test_id=test_id,
            category_id=self.CATEGORY_ID,
            test_name="Orthogonal Basis Rotation (e1 to e2 via exp(-e12*pi/4))",
            passed=passed,
            execution_time_ms=t_ms,
            input_hash=inp_h,
            output_hash=out_h,
            failure_code=None if passed else "F002",
            details=details
        ))

        return self.results
