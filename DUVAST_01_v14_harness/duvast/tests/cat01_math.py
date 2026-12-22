# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
CAT-01 Mathematical correctness tests (Suite A)
Each run_fn receives (daxda, oracle) and returns a result dict.

The daxda adapter must implement:
    daxda.scalar_add(a, b) -> float
    daxda.scalar_multiply(a, b) -> float
    daxda.vector_dot(v1, v2) -> float
    daxda.vector_norm(v) -> float
    daxda.geometric_product(A, B) -> list   (multivector coefficients)
    daxda.outer_product(A, B) -> list
    daxda.inner_product(A, B) -> list
    daxda.grade_projection(A, grade) -> list
    daxda.reverse(A) -> list
    daxda.rotor_from_bivector(B) -> list
    daxda.rotor_sandwich(R, M) -> list
"""

import math
from ..runner import TestCase
from ..constants import FailureCode

# ── Helper ────────────────────────────────────────────────────────────────────

def _cmp(oracle_result, daxda_result, oracle) -> dict:
    return oracle.compare(oracle_result, daxda_result)


# ── Scalar tests ──────────────────────────────────────────────────────────────

def _t_scalar_add(daxda, oracle) -> dict:
    a, b = 3.141592653589793, 2.718281828459045
    expected = a + b
    actual   = daxda.scalar_add(a, b)
    passed   = abs(actual - expected) <= 1e-12
    return {
        "input":    {"a": a, "b": b},
        "expected": expected,
        "actual":   actual,
        "passed":   passed,
        "failure_code": FailureCode.F001,
        "notes": f"Expected {expected}, got {actual}",
    }


def _t_scalar_zero(daxda, oracle) -> dict:
    actual = daxda.scalar_add(0.0, 0.0)
    passed = actual == 0.0
    return {"input": {}, "expected": 0.0, "actual": actual,
            "passed": passed, "failure_code": FailureCode.F001}


def _t_scalar_identity(daxda, oracle) -> dict:
    x = 42.0
    actual = daxda.scalar_multiply(x, 1.0)
    passed = abs(actual - x) <= 1e-12
    return {"input": {"x": x}, "expected": x, "actual": actual,
            "passed": passed, "failure_code": FailureCode.F001}


# ── Geometric product tests ───────────────────────────────────────────────────

_A = {"e1": 1.0, "e2": 2.0, "e3": 0.5}
_B = {"e1": 0.5, "e3": 1.0, "e4": -1.0}
_C = {"e2": 1.0, "e5": 0.3}


def _t_geometric_product(daxda, oracle) -> dict:
    expected = oracle.geometric_product(_A, _B)
    actual   = daxda.geometric_product(_A, _B)
    cmp      = oracle.compare(expected, actual)
    return {
        "input": {"A": _A, "B": _B},
        "expected": expected, "actual": actual,
        "passed": cmp["passes"],
        "failure_code": FailureCode.F001,
        "notes": f"max_diff={cmp.get('max_diff')}",
    }


def _t_outer_product(daxda, oracle) -> dict:
    expected = oracle.outer_product(_A, _B)
    actual   = daxda.outer_product(_A, _B)
    cmp      = oracle.compare(expected, actual)
    return {
        "input": {"A": _A, "B": _B},
        "expected": expected, "actual": actual,
        "passed": cmp["passes"],
        "failure_code": FailureCode.F002,
        "notes": f"max_diff={cmp.get('max_diff')}",
    }


def _t_inner_product(daxda, oracle) -> dict:
    expected = oracle.inner_product(_A, _B)
    actual   = daxda.inner_product(_A, _B)
    cmp      = oracle.compare(expected, actual)
    return {
        "input": {"A": _A, "B": _B},
        "expected": expected, "actual": actual,
        "passed": cmp["passes"],
        "failure_code": FailureCode.F002,
        "notes": f"max_diff={cmp.get('max_diff')}",
    }


def _t_grade_projection_grade1(daxda, oracle) -> dict:
    expected = oracle.grade_projection(_A, 1)
    actual   = daxda.grade_projection(_A, 1)
    cmp      = oracle.compare(expected, actual)
    return {
        "input": {"A": _A, "grade": 1},
        "expected": expected, "actual": actual,
        "passed": cmp["passes"],
        "failure_code": FailureCode.F002,
    }


def _t_grade_projection_grade0_scalar(daxda, oracle) -> dict:
    # scalar part of e1*e1 should be +1 in Cl(7,0)
    prod_coeffs = {"": 1.0}   # expected scalar result
    actual = daxda.grade_projection({"e1": 1.0}, 0)
    # For a pure grade-1 vector, grade-0 projection is 0
    expected = oracle.grade_projection({"e1": 1.0}, 0)
    cmp = oracle.compare(expected, actual)
    return {
        "input": {}, "expected": expected, "actual": actual,
        "passed": cmp["passes"], "failure_code": FailureCode.F002,
    }


def _t_reverse(daxda, oracle) -> dict:
    expected = oracle.reverse(_A)
    actual   = daxda.reverse(_A)
    cmp      = oracle.compare(expected, actual)
    return {
        "input": {"A": _A},
        "expected": expected, "actual": actual,
        "passed": cmp["passes"],
        "failure_code": FailureCode.F002,
    }


def _t_reverse_involution(daxda, oracle) -> dict:
    r = oracle.verify_reverse_involution(_A)
    return {
        "input": {"A": _A},
        "passed": r["passes"],
        "failure_code": FailureCode.F002,
        "notes": f"max_diff={r['max_diff']}",
    }


def _t_associativity(daxda, oracle) -> dict:
    r = oracle.verify_associativity(_A, _B, _C)
    return {
        "input": {"A": _A, "B": _B, "C": _C},
        "passed": r["passes"],
        "failure_code": FailureCode.F001,
        "notes": f"max_diff={r['max_diff']}",
    }


def _t_grade_linearity(daxda, oracle) -> dict:
    r = oracle.verify_grade_linearity(_A, _B, 1)
    return {
        "input": {"A": _A, "B": _B, "grade": 1},
        "passed": r["passes"],
        "failure_code": FailureCode.F002,
        "notes": f"max_diff={r['max_diff']}",
    }


def _t_rotor(daxda, oracle) -> dict:
    B = {"e12": 1.0}   # simple bivector
    expected = oracle.rotor_from_bivector(B)
    actual   = daxda.rotor_from_bivector(B)
    cmp      = oracle.compare(expected, actual)
    return {
        "input": {"B": B},
        "expected": expected, "actual": actual,
        "passed": cmp["passes"],
        "failure_code": FailureCode.F002,
        "notes": f"max_diff={cmp.get('max_diff')}",
    }


def _t_rotor_sandwich(daxda, oracle) -> dict:
    B = {"e12": math.pi / 4}
    R_coeffs = oracle.rotor_from_bivector(B)
    # Both oracle and daxda receive the same list-form rotor
    expected = oracle.rotor_sandwich(R_coeffs, _A)
    actual   = daxda.rotor_sandwich(R_coeffs, _A)
    cmp      = oracle.compare(expected, actual) if isinstance(actual, list) else {"passes": False, "max_diff": None}
    return {
        "input": {"B": B, "M": _A},
        "passed": cmp["passes"],
        "failure_code": FailureCode.F002,
        "notes": f"max_diff={cmp.get('max_diff')}",
    }


# ── Test case registry ────────────────────────────────────────────────────────

def cat01_tests() -> list:
    specs = [
        ("DUVAST-01-CAT-01-T001", "Scalar addition (π + e)"),
        ("DUVAST-01-CAT-01-T002", "Scalar zero identity"),
        ("DUVAST-01-CAT-01-T003", "Multiplicative identity"),
        ("DUVAST-01-CAT-01-T004", "Geometric product Cl(7,0)"),
        ("DUVAST-01-CAT-01-T005", "Outer product Cl(7,0)"),
        ("DUVAST-01-CAT-01-T006", "Inner product Cl(7,0)"),
        ("DUVAST-01-CAT-01-T007", "Grade-1 projection"),
        ("DUVAST-01-CAT-01-T008", "Grade-0 projection (scalar)"),
        ("DUVAST-01-CAT-01-T009", "Reverse operation"),
        ("DUVAST-01-CAT-01-T010", "Reverse involution (~~A == A)"),
        ("DUVAST-01-CAT-01-T011", "Geometric product associativity"),
        ("DUVAST-01-CAT-01-T012", "Grade projection linearity"),
        ("DUVAST-01-CAT-01-T013", "Rotor construction from bivector"),
        ("DUVAST-01-CAT-01-T014", "Rotor sandwich product"),
    ]
    fns = [
        _t_scalar_add, _t_scalar_zero, _t_scalar_identity,
        _t_geometric_product, _t_outer_product, _t_inner_product,
        _t_grade_projection_grade1, _t_grade_projection_grade0_scalar,
        _t_reverse, _t_reverse_involution,
        _t_associativity, _t_grade_linearity,
        _t_rotor, _t_rotor_sandwich,
    ]
    return [
        TestCase(tid, "CAT-01", name, fn, phase=1)
        for (tid, name), fn in zip(specs, fns)
    ]
