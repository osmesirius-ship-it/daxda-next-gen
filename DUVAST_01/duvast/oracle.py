# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DUVAST-01 Reference Oracle (Pure-NumPy Cl(7,0) Geometric Algebra)
==================================================================
Independent mathematical ground truth for CAT-01 and CAT-02.
Verifies geometric products, outer products, inner products, grade projections,
reverses, rotors, and multivector norms without external Clifford dependencies.

Space: Cl(7,0) — 128-dimensional Euclidean Clifford Algebra.
Basis: {e1, e2, e3, e4, e5, e6, e7} with e_i * e_i = +1 and e_i * e_j = -e_j * e_i (i != j).
"""

from __future__ import annotations
import math
import json
import hashlib
from typing import Dict, List, Tuple, Optional, Any
from dataclasses import dataclass, field
import numpy as np


def _build_cl7_tables() -> Tuple[np.ndarray, np.ndarray]:
    """
    Build exact multiplication and blade transition tables for Cl(7,0).
    Dimension = 2^7 = 128 basis blades.
    """
    sign_table = np.zeros((128, 128), dtype=np.int8)
    blade_table = np.zeros((128, 128), dtype=np.uint8)

    for a in range(128):
        a_bits = [k for k in range(7) if (a & (1 << k))]
        for b in range(128):
            b_bits = [k for k in range(7) if (b & (1 << k))]
            seq = a_bits + b_bits
            swaps = 0
            arr = list(seq)
            n = len(arr)
            for i in range(n):
                for j in range(0, n - i - 1):
                    if arr[j] > arr[j + 1]:
                        arr[j], arr[j + 1] = arr[j + 1], arr[j]
                        swaps += 1
            sign = -1 if (swaps % 2) else 1
            sign_table[a, b] = sign
            blade_table[a, b] = a ^ b

    return sign_table, blade_table


# Global precomputed tables (immutable)
SIGN_TABLE, BLADE_TABLE = _build_cl7_tables()
TABLES_HASH = hashlib.sha256(SIGN_TABLE.tobytes() + BLADE_TABLE.tobytes()).hexdigest()

# Basis blade grade lookup table
GRADE_LOOKUP = np.array([bin(i).count('1') for i in range(128)], dtype=np.uint8)

# Canonical basis labels: 0="scalar", 1="e1", 2="e2", 3="e12", etc.
BASIS_NAMES: List[str] = []
for idx in range(128):
    if idx == 0:
        BASIS_NAMES.append("1")
    else:
        indices = [str(k + 1) for k in range(7) if (idx & (1 << k))]
        BASIS_NAMES.append("e" + "".join(indices))


@dataclass
class MultivectorCl7:
    """128-dimensional multivector in Cl(7,0)."""
    coeffs: np.ndarray = field(default_factory=lambda: np.zeros(128, dtype=np.float64))

    def __post_init__(self):
        if not isinstance(self.coeffs, np.ndarray) or self.coeffs.shape != (128,):
            self.coeffs = np.array(self.coeffs, dtype=np.float64).reshape(128)

    @classmethod
    def from_scalar(cls, s: float) -> MultivectorCl7:
        mv = cls()
        mv.coeffs[0] = float(s)
        return mv

    @classmethod
    def basis(cls, name_or_idx: str | int) -> MultivectorCl7:
        mv = cls()
        if isinstance(name_or_idx, int):
            if 0 <= name_or_idx < 128:
                mv.coeffs[name_or_idx] = 1.0
                return mv
            raise ValueError(f"Basis index {name_or_idx} out of bounds [0, 127]")
        name = name_or_idx.strip()
        if name in BASIS_NAMES:
            mv.coeffs[BASIS_NAMES.index(name)] = 1.0
            return mv
        # Handle "e1", "e2", etc.
        if name.startswith("e") and name[1:].isdigit():
            vec_idx = int(name[1:])
            if 1 <= vec_idx <= 7:
                mv.coeffs[1 << (vec_idx - 1)] = 1.0
                return mv
        raise ValueError(f"Unknown basis name: {name_or_idx}")

    @classmethod
    def vector(cls, components: List[float]) -> MultivectorCl7:
        """Create a 1-vector from 7 components [e1..e7]."""
        mv = cls()
        for i, val in enumerate(components[:7]):
            mv.coeffs[1 << i] = float(val)
        return mv

    def copy(self) -> MultivectorCl7:
        return MultivectorCl7(self.coeffs.copy())

    def __repr__(self) -> str:
        parts = []
        for i in range(128):
            val = self.coeffs[i]
            if abs(val) > 1e-12:
                parts.append(f"{val:+.6f}*{BASIS_NAMES[i]}")
        return " + ".join(parts) if parts else "0.0"

    def __add__(self, other: MultivectorCl7 | float) -> MultivectorCl7:
        if isinstance(other, (int, float)):
            res = self.coeffs.copy()
            res[0] += float(other)
            return MultivectorCl7(res)
        return MultivectorCl7(self.coeffs + other.coeffs)

    def __sub__(self, other: MultivectorCl7 | float) -> MultivectorCl7:
        if isinstance(other, (int, float)):
            res = self.coeffs.copy()
            res[0] -= float(other)
            return MultivectorCl7(res)
        return MultivectorCl7(self.coeffs - other.coeffs)

    def __mul__(self, other: MultivectorCl7 | float) -> MultivectorCl7:
        """Geometric product A * B or scalar multiplication."""
        if isinstance(other, (int, float)):
            return MultivectorCl7(self.coeffs * float(other))
        res = np.zeros(128, dtype=np.float64)
        # Vectorized outer multiplication using precomputed tables
        nonzero_a = np.flatnonzero(abs(self.coeffs) > 1e-15)
        nonzero_b = np.flatnonzero(abs(other.coeffs) > 1e-15)
        for a in nonzero_a:
            val_a = self.coeffs[a]
            signs = SIGN_TABLE[a, nonzero_b]
            targets = BLADE_TABLE[a, nonzero_b]
            vals_b = other.coeffs[nonzero_b]
            contrib = val_a * signs * vals_b
            np.add.at(res, targets, contrib)
        return MultivectorCl7(res)

    def __rmul__(self, other: float) -> MultivectorCl7:
        return self.__mul__(other)

    def __xor__(self, other: MultivectorCl7) -> MultivectorCl7:
        """Wedge (outer) product A ^ B."""
        res = np.zeros(128, dtype=np.float64)
        nonzero_a = np.flatnonzero(abs(self.coeffs) > 1e-15)
        nonzero_b = np.flatnonzero(abs(other.coeffs) > 1e-15)
        for a in nonzero_a:
            val_a = self.coeffs[a]
            grade_a = GRADE_LOOKUP[a]
            for b in nonzero_b:
                if (a & b) == 0:  # disjoint blades
                    grade_b = GRADE_LOOKUP[b]
                    target = BLADE_TABLE[a, b]
                    if GRADE_LOOKUP[target] == grade_a + grade_b:
                        res[target] += val_a * SIGN_TABLE[a, b] * other.coeffs[b]
        return MultivectorCl7(res)

    def __or__(self, other: MultivectorCl7) -> MultivectorCl7:
        """Inner product A | B (Hestenes contraction)."""
        res = np.zeros(128, dtype=np.float64)
        nonzero_a = np.flatnonzero(abs(self.coeffs) > 1e-15)
        nonzero_b = np.flatnonzero(abs(other.coeffs) > 1e-15)
        for a in nonzero_a:
            val_a = self.coeffs[a]
            grade_a = GRADE_LOOKUP[a]
            for b in nonzero_b:
                grade_b = GRADE_LOOKUP[b]
                target = BLADE_TABLE[a, b]
                expected_grade = abs(grade_a - grade_b)
                if GRADE_LOOKUP[target] == expected_grade and (grade_a > 0 and grade_b > 0):
                    res[target] += val_a * SIGN_TABLE[a, b] * other.coeffs[b]
        return MultivectorCl7(res)

    def __invert__(self) -> MultivectorCl7:
        """Reverse involution ~M."""
        res = self.coeffs.copy()
        # For blade of grade k, reverse sign is (-1)^(k*(k-1)//2)
        for k in range(128):
            g = int(GRADE_LOOKUP[k])
            if (g * (g - 1) // 2) % 2 == 1:
                res[k] = -res[k]
        return MultivectorCl7(res)

    def grade_project(self, k: int) -> MultivectorCl7:
        """Grade projection <M>_k."""
        mask = (GRADE_LOOKUP == k)
        res = np.zeros(128, dtype=np.float64)
        res[mask] = self.coeffs[mask]
        return MultivectorCl7(res)

    @property
    def scalar(self) -> float:
        return float(self.coeffs[0])

    def norm_squared(self) -> float:
        """Scalar part of M * ~M."""
        rev = ~self
        prod = self * rev
        return float(prod.coeffs[0])

    def norm(self) -> float:
        ns = self.norm_squared()
        return math.sqrt(max(0.0, ns))

    def to_dict(self) -> Dict[str, float]:
        out = {}
        for i in range(128):
            if abs(self.coeffs[i]) > 1e-15:
                out[BASIS_NAMES[i]] = float(self.coeffs[i])
        return out


@dataclass
class OracleVerificationResult:
    passed: bool
    operation: str
    expected_hash: str
    actual_hash: str
    max_error: float
    tolerance: float
    failure_code: Optional[str] = None
    details: Dict[str, Any] = field(default_factory=dict)


class Cl7Oracle:
    """
    Pinned Reference Oracle for Cl(7,0) Clifford Algebra calculations.
    Provides independent ground truth calculation and strict invariant checks.
    """
    ORACLE_ID = "DUVAST-ORACLE-01"
    ALGEBRA = "Cl(7,0)"
    METRIC = "positive_definite"
    DIMENSION = 128
    BASIS = ["e1", "e2", "e3", "e4", "e5", "e6", "e7"]
    TOLERANCE_EXACT = 0.0
    TOLERANCE_FLOAT = 1e-12

    def __init__(self):
        self.configuration_hash = self._compute_config_hash()

    def _compute_config_hash(self) -> str:
        config_block = {
            "oracle_id": self.ORACLE_ID,
            "library": "numpy_pure_cl7",
            "version": "1.0.0-hardened",
            "algebra": self.ALGEBRA,
            "metric": self.METRIC,
            "dimension": self.DIMENSION,
            "basis": self.BASIS,
            "tables_sha256": TABLES_HASH
        }
        serialized = json.dumps(config_block, sort_keys=True)
        return hashlib.sha256(serialized.encode("utf-8")).hexdigest()

    def get_config_dict(self) -> Dict[str, Any]:
        return {
            "oracle_id": self.ORACLE_ID,
            "library": "numpy_pure_cl7",
            "version": "1.0.0-hardened",
            "algebra": self.ALGEBRA,
            "metric": self.METRIC,
            "dimension": self.DIMENSION,
            "basis": self.BASIS,
            "configuration_hash": self.configuration_hash,
            "tables_sha256": TABLES_HASH
        }

    # Reference Calculation Methods
    def geometric_product(self, a: MultivectorCl7, b: MultivectorCl7) -> MultivectorCl7:
        return a * b

    def outer_product(self, a: MultivectorCl7, b: MultivectorCl7) -> MultivectorCl7:
        return a ^ b

    def inner_product(self, a: MultivectorCl7, b: MultivectorCl7) -> MultivectorCl7:
        return a | b

    def grade_projection(self, m: MultivectorCl7, grade: int) -> MultivectorCl7:
        return m.grade_project(grade)

    def reverse(self, m: MultivectorCl7) -> MultivectorCl7:
        return ~m

    def rotor_from_bivector(self, bivector: MultivectorCl7, theta: float) -> MultivectorCl7:
        """
        Construct rotor R = exp(-B * theta / 2) where B is a normalized bivector (B^2 = -1).
        In positive-definite Cl(7,0), e_i e_j (i != j) satisfies (e_ij)^2 = -1.
        R = cos(theta/2) - sin(theta/2) * B.
        """
        # Ensure B is strictly grade 2
        b_grade2 = bivector.grade_project(2)
        norm_b = b_grade2.norm()
        if norm_b < 1e-15:
            # Identity rotor
            return MultivectorCl7.from_scalar(1.0)
        unit_b = b_grade2 * (1.0 / norm_b)
        half_theta = theta / 2.0
        cos_part = math.cos(half_theta)
        sin_part = math.sin(half_theta)
        return MultivectorCl7.from_scalar(cos_part) - (unit_b * sin_part)

    def rotor_sandwich(self, r: MultivectorCl7, m: MultivectorCl7) -> MultivectorCl7:
        """Sandwich product R * M * ~R."""
        r_rev = ~r
        return (r * m) * r_rev

    def multivector_norm(self, m: MultivectorCl7) -> float:
        return m.norm()

    # Verification and Validation
    def verify_against_oracle(
        self,
        operation: str,
        actual: MultivectorCl7 | float,
        expected: MultivectorCl7 | float,
        tolerance: float = 1e-12
    ) -> OracleVerificationResult:
        """
        Compare DAXDA output against Oracle ground truth.
        Returns OracleVerificationResult with failure code F001 or F002 if tolerance is exceeded.
        """
        if isinstance(expected, MultivectorCl7) and isinstance(actual, MultivectorCl7):
            diff = np.max(np.abs(actual.coeffs - expected.coeffs))
            passed = bool(diff <= tolerance)
            exp_bytes = expected.coeffs.tobytes()
            act_bytes = actual.coeffs.tobytes()
        elif isinstance(expected, (int, float)) and isinstance(actual, (int, float)):
            diff = abs(float(actual) - float(expected))
            passed = bool(diff <= tolerance)
            exp_bytes = str(float(expected)).encode("utf-8")
            act_bytes = str(float(actual)).encode("utf-8")
        else:
            diff = float("inf")
            passed = False
            exp_bytes = b"type_mismatch"
            act_bytes = b"type_mismatch"

        exp_hash = hashlib.sha256(exp_bytes).hexdigest()
        act_hash = hashlib.sha256(act_bytes).hexdigest()

        failure_code = None
        if not passed:
            if operation in ("rotor_action", "sandwich_product", "grade_projection", "rotation"):
                failure_code = "F002"  # Geometric transformation error
            else:
                failure_code = "F001"  # Mathematical incorrectness

        return OracleVerificationResult(
            passed=passed,
            operation=operation,
            expected_hash=exp_hash,
            actual_hash=act_hash,
            max_error=float(diff),
            tolerance=tolerance,
            failure_code=failure_code,
            details={"diff": float(diff), "tolerance": tolerance}
        )
