# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DUVAST-01 Reference Oracle — Supplement A
Pure-numpy implementation of Cl(7,0) geometric algebra.

No external dependencies beyond numpy (pre-installed everywhere).
Provides the independent mathematical ground truth for CAT-01 and CAT-02.

Algebra: Cl(7,0) — 7 basis vectors, positive-definite metric (+1,...,+1)
Dimension: 2^7 = 128
Basis blades encoded as bit-integers 0..127.
  0   = scalar (grade 0)
  1   = e1     (bit 0)
  2   = e2     (bit 1)
  3   = e1^e2  (bits 0,1)
  ...
  127 = e1^e2^e3^e4^e5^e6^e7

Blade names accepted in coefficient dicts:
  ""   = scalar
  "e1".."e7" = grade-1
  "e12","e13",... = grade-2 (sorted index string)
  "e123",... etc.
"""

import hashlib
import json
import math
import numpy as np
from typing import Union

ORACLE_ID      = "DUVAST-ORACLE-01"
ORACLE_LIB     = "numpy"
ORACLE_VERSION = np.__version__
TOLERANCE      = 1e-12
DIM            = 128   # 2^7


# ── Blade encoding ────────────────────────────────────────────────────────────

def _blade_name_to_int(name: str) -> int:
    """Convert blade name string to bit-integer index."""
    if name == "" or name == "1":
        return 0
    # Strip leading 'e'
    if name.startswith("e"):
        name = name[1:]
    if not name:
        return 0
    bits = 0
    for ch in name:
        idx = int(ch) - 1   # e1 → bit 0, e7 → bit 6
        bits |= (1 << idx)
    return bits


def _int_to_blade_name(b: int) -> str:
    if b == 0:
        return ""
    indices = [str(i+1) for i in range(7) if (b >> i) & 1]
    return "e" + "".join(indices)


def _coeffs_to_mv(coeffs: dict) -> np.ndarray:
    mv = np.zeros(DIM, dtype=float)
    for name, val in coeffs.items():
        idx = _blade_name_to_int(name)
        mv[idx] += val
    return mv


def _mv_to_list(mv: np.ndarray) -> list:
    return mv.tolist()


# ── Geometric product sign ────────────────────────────────────────────────────

def _gp_blade(a: int, b: int) -> tuple[int, int]:
    """
    Compute (sign, result_blade) for geometric product of blade a and blade b
    in Cl(7,0) with positive-definite metric.
    """
    sign = 1
    # Move each set bit of a past the lower bits of b, counting swaps
    a_work = a
    while a_work:
        lsb = a_work & (-a_work)
        bit_pos = lsb.bit_length() - 1
        # Bits in b strictly lower than bit_pos → each one is a swap
        lower_mask = (1 << bit_pos) - 1
        swaps = bin(b & lower_mask).count('1')
        sign *= (-1) ** swaps
        a_work ^= lsb

    # Shared bits: e_i^2 = +1 (positive definite), commute them in
    # For shared bits, each squaring is +1 — but we need extra swaps to bring
    # them together. For bit i shared between a and b: count bits in a above i
    # and in b below i that are NOT shared — each is a swap.
    # Simpler: use the standard "count inversions" formula.
    shared = a & b
    result = a ^ b   # XOR cancels shared bits

    # Recompute sign with the standard algorithm:
    # sign = (-1)^( number of (i,j) pairs with i in a-bits, j in b-bits, i > j )
    sign = 1
    b_bits = [i for i in range(7) if (b >> i) & 1]
    for bit_a in range(7):
        if not ((a >> bit_a) & 1):
            continue
        # Count b-bits strictly less than bit_a
        for bit_b in b_bits:
            if bit_b < bit_a:
                sign *= -1
        # If bit_a is also in b: e_i^2 = +1, so sign stays (multiply by +1)

    return sign, result


# Pre-build full 128x128 multiplication table for speed
_GP_SIGN  = np.zeros((DIM, DIM), dtype=np.int8)
_GP_BLADE = np.zeros((DIM, DIM), dtype=np.int16)

for _a in range(DIM):
    for _b in range(DIM):
        _s, _r = _gp_blade(_a, _b)
        _GP_SIGN[_a, _b]  = _s
        _GP_BLADE[_a, _b] = _r


def _geometric_product_mv(a_mv: np.ndarray, b_mv: np.ndarray) -> np.ndarray:
    result = np.zeros(DIM, dtype=float)
    a_nz = np.nonzero(a_mv)[0]
    b_nz = np.nonzero(b_mv)[0]
    for ai in a_nz:
        for bi in b_nz:
            s = int(_GP_SIGN[ai, bi])
            r = int(_GP_BLADE[ai, bi])
            result[r] += s * a_mv[ai] * b_mv[bi]
    return result


def _grade(blade_int: int) -> int:
    return bin(blade_int).count('1')


def _reverse_mv(mv: np.ndarray) -> np.ndarray:
    result = mv.copy()
    for i in range(DIM):
        g = _grade(i)
        # Reverse sign: (-1)^(g*(g-1)/2)
        sign = (-1) ** (g * (g - 1) // 2)
        result[i] *= sign
    return result


def _grade_project(mv: np.ndarray, grade: int) -> np.ndarray:
    result = np.zeros(DIM, dtype=float)
    for i in range(DIM):
        if _grade(i) == grade:
            result[i] = mv[i]
    return result


def _outer_product_mv(a_mv: np.ndarray, b_mv: np.ndarray) -> np.ndarray:
    """Outer product: sum of grade-(r+s) components of geometric products."""
    result = np.zeros(DIM, dtype=float)
    a_nz = np.nonzero(a_mv)[0]
    b_nz = np.nonzero(b_mv)[0]
    for ai in a_nz:
        for bi in b_nz:
            # Outer product only for non-overlapping blades
            if (ai & bi) == 0:
                s = int(_GP_SIGN[ai, bi])
                r = int(_GP_BLADE[ai, bi])
                result[r] += s * a_mv[ai] * b_mv[bi]
    return result


def _inner_product_mv(a_mv: np.ndarray, b_mv: np.ndarray) -> np.ndarray:
    """Left contraction inner product."""
    result = np.zeros(DIM, dtype=float)
    a_nz = np.nonzero(a_mv)[0]
    b_nz = np.nonzero(b_mv)[0]
    for ai in a_nz:
        for bi in b_nz:
            ga = _grade(ai)
            gb = _grade(bi)
            if gb >= ga and (ai & bi) == ai:  # left contraction condition
                s = int(_GP_SIGN[ai, bi])
                r = int(_GP_BLADE[ai, bi])
                result[r] += s * a_mv[ai] * b_mv[bi]
    return result


# ── Oracle class ──────────────────────────────────────────────────────────────

def oracle_config_hash() -> str:
    config = {
        "oracle_id":  ORACLE_ID,
        "library":    ORACLE_LIB,
        "algebra":    "Cl(7,0)",
        "metric":     "positive_definite",
        "basis":      ["e1","e2","e3","e4","e5","e6","e7"],
        "dim":        DIM,
        "tolerance":  TOLERANCE,
    }
    return hashlib.sha256(json.dumps(config, sort_keys=True).encode()).hexdigest()


class Oracle:
    def __init__(self):
        self._config_hash = oracle_config_hash()

    @property
    def config_hash(self) -> str:
        return self._config_hash

    def _in(self, coeffs: dict) -> np.ndarray:
        return _coeffs_to_mv(coeffs)

    def geometric_product(self, A: dict, B: dict) -> list:
        return _mv_to_list(_geometric_product_mv(self._in(A), self._in(B)))

    def outer_product(self, A: dict, B: dict) -> list:
        return _mv_to_list(_outer_product_mv(self._in(A), self._in(B)))

    def inner_product(self, A: dict, B: dict) -> list:
        return _mv_to_list(_inner_product_mv(self._in(A), self._in(B)))

    def grade_projection(self, A: dict, grade: int) -> list:
        return _mv_to_list(_grade_project(self._in(A), grade))

    def reverse(self, A: dict) -> list:
        return _mv_to_list(_reverse_mv(self._in(A)))

    def norm_squared(self, A: dict) -> float:
        mv = self._in(A)
        rv = _reverse_mv(mv)
        return float(_geometric_product_mv(mv, rv)[0])

    def norm(self, A: dict) -> float:
        ns = self.norm_squared(A)
        return math.sqrt(abs(ns))

    def rotor_from_bivector(self, B: dict) -> list:
        """R = cos(|B|/2) - sin(|B|/2)/|B| * B"""
        bv = self._in(B)
        norm_b = self.norm(B)
        if norm_b < TOLERANCE:
            r = np.zeros(DIM, dtype=float); r[0] = 1.0
            return _mv_to_list(r)
        half = norm_b / 2.0
        scalar_part = np.zeros(DIM, dtype=float)
        scalar_part[0] = math.cos(half)
        R = scalar_part - (math.sin(half) / norm_b) * bv
        return _mv_to_list(R)

    def rotor_sandwich(self, R_coeffs: Union[dict, list], M_coeffs: dict) -> list:
        """R M ~R"""
        if isinstance(R_coeffs, list):
            R = np.array(R_coeffs, dtype=float)
        else:
            R = self._in(R_coeffs)
        M = self._in(M_coeffs)
        R_rev = _reverse_mv(R)
        return _mv_to_list(_geometric_product_mv(_geometric_product_mv(R, M), R_rev))

    def verify_associativity(self, A: dict, B: dict, C: dict) -> dict:
        a = self._in(A); b = self._in(B); c = self._in(C)
        lhs = _geometric_product_mv(_geometric_product_mv(a, b), c)
        rhs = _geometric_product_mv(a, _geometric_product_mv(b, c))
        diff = float(np.max(np.abs(lhs - rhs)))
        return {"lhs": lhs.tolist(), "rhs": rhs.tolist(),
                "max_diff": diff, "passes": diff <= TOLERANCE}

    def verify_grade_linearity(self, A: dict, B: dict, grade: int) -> dict:
        a = self._in(A); b = self._in(B)
        lhs = _grade_project(a + b, grade)
        rhs = _grade_project(a, grade) + _grade_project(b, grade)
        diff = float(np.max(np.abs(lhs - rhs)))
        return {"max_diff": diff, "passes": diff <= TOLERANCE}

    def verify_reverse_involution(self, A: dict) -> dict:
        a = self._in(A)
        aa = _reverse_mv(_reverse_mv(a))
        diff = float(np.max(np.abs(a - aa)))
        return {"max_diff": diff, "passes": diff <= TOLERANCE}

    def compare(self, oracle_result: list, daxda_result: list) -> dict:
        if daxda_result is None:
            return {"passes": False, "error": "daxda_result is None"}
        try:
            o = np.array(oracle_result, dtype=float)
            d = np.array(daxda_result, dtype=float)
        except (TypeError, ValueError) as e:
            return {"passes": False, "error": str(e)}
        if o.shape != d.shape:
            return {"passes": False, "error": "shape_mismatch",
                    "oracle_shape": list(o.shape), "daxda_shape": list(d.shape)}
        diff = float(np.max(np.abs(o - d)))
        return {"passes": diff <= TOLERANCE, "max_diff": diff, "tolerance": TOLERANCE}
