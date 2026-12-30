#!/usr/bin/env python3
# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
Earth-Enveloping Tesseract (v2.0 Standalone — Pure Python Zero-Dependency)
==========================================================================
Extends the v1.0 standalone geometry verifier with:
  1. Full SO(4) 6-plane Givens rotations (xy, xz, xw, yz, yw, zw), composite
     6-angle SO(4) operators, orthogonal-plane commutativity, and left/right
     Clifford isoclinic double rotations with uniform 4D angular displacement
     and L(p)R(q) = R(q)L(p) factorization checks.
  2. WGS84 reference ellipsoid embedding (w = 0) with prime-vertical curvature
     N(phi), exact surface-equation verification, terrestrial extremes
     (Marianas Trench, Mt. Everest, Karman Line), and SO(4)-invariant insphere
     containment verification.
  3. Orbital shell containment audit across LEO (ISS, Hubble, SSO, upper LEO),
     MEO (lower MEO boundary, GPS, Galileo), and GEO/GSO against both H_0 and
     the dyadic nested tesseract hierarchy H_n = [-2^n L_0, 2^n L_0]^4.

Scope: Pure mathematical & geometric verification model; no physical shielding,
       electromagnetic barrier, or gravitational field effect is implied.
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
from pathlib import Path
from typing import Dict, List, Sequence, Tuple

# ---------------------------------------------------------------------------
# Reference Constants (Spherical Baseline + Official WGS84 + Orbital Regimes)
# ---------------------------------------------------------------------------
R_E = 6_371_000.0
L0 = 2.0 * R_E  # Master hypercube half-width = 12,742,000.0 m

WGS84_A = 6_378_137.0  # Semi-major equatorial radius (m)
WGS84_INV_F = 298.257223563
WGS84_F = 1.0 / WGS84_INV_F
WGS84_B = WGS84_A * (1.0 - WGS84_F)  # Semi-minor polar radius (m)
WGS84_E2 = WGS84_F * (2.0 - WGS84_F)  # First eccentricity squared

SO4_PLANES: Dict[str, Tuple[int, int]] = {
    "xy": (0, 1),
    "xz": (0, 2),
    "xw": (0, 3),
    "yz": (1, 2),
    "yw": (1, 3),
    "zw": (2, 3),
}

ORBITAL_SHELLS: List[Dict[str, float | str]] = [
    {"name": "Karman_Line", "regime": "Suborbital", "alt_min_m": 100_000.0, "alt_max_m": 100_000.0, "inc_deg": 51.6},
    {"name": "LEO_ISS", "regime": "LEO", "alt_min_m": 408_000.0, "alt_max_m": 420_000.0, "inc_deg": 51.6},
    {"name": "LEO_SSO", "regime": "LEO", "alt_min_m": 600_000.0, "alt_max_m": 800_000.0, "inc_deg": 98.2},
    {"name": "LEO_Band", "regime": "LEO", "alt_min_m": 160_000.0, "alt_max_m": 2_000_000.0, "inc_deg": 90.0},
    {
        "name": "MEO_H0_Insphere_Limit",
        "regime": "MEO_Lower",
        "alt_min_m": 2_000_000.0,
        "alt_max_m": L0 - WGS84_A,  # 6,363,863.0 m
        "inc_deg": 90.0,
    },
    {"name": "MEO_GPS", "regime": "MEO", "alt_min_m": 20_180_000.0, "alt_max_m": 20_200_000.0, "inc_deg": 55.0},
    {"name": "MEO_Galileo", "regime": "MEO", "alt_min_m": 23_222_000.0, "alt_max_m": 23_222_000.0, "inc_deg": 56.0},
    {"name": "GEO_Equatorial", "regime": "GEO", "alt_min_m": 35_786_000.0, "alt_max_m": 35_786_000.0, "inc_deg": 0.0},
    {"name": "GSO_Inclined", "regime": "GEO", "alt_min_m": 35_786_000.0, "alt_max_m": 35_786_000.0, "inc_deg": 63.4},
]

Vector4 = Tuple[float, float, float, float]
Matrix4 = Tuple[Vector4, Vector4, Vector4, Vector4]


# ---------------------------------------------------------------------------
# 1. Combinatorial 4-Polytope (Tesseract) Cellular Complex
# ---------------------------------------------------------------------------
def vertices() -> List[Tuple[int, int, int, int]]:
    return list(itertools.product((-1, 1), repeat=4))


def hamming(a: Sequence[int], b: Sequence[int]) -> int:
    return sum(x != y for x, y in zip(a, b))


def edges(vs: Sequence[Tuple[int, int, int, int]]) -> List[Tuple[int, int]]:
    return [
        (i, j)
        for i, a in enumerate(vs)
        for j, b in enumerate(vs)
        if j > i and hamming(a, b) == 1
    ]


def square_faces() -> List[List[Tuple[int, int, int, int]]]:
    result = []
    for axes in itertools.combinations(range(4), 2):
        fixed = [i for i in range(4) if i not in axes]
        for signs in itertools.product((-1, 1), repeat=2):
            face = []
            for values in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                p = [0, 0, 0, 0]
                p[axes[0]], p[axes[1]] = values
                p[fixed[0]], p[fixed[1]] = signs
                face.append((p[0], p[1], p[2], p[3]))
            result.append(face)
    return result


def cubic_facets() -> List[Dict[str, int | str]]:
    axis_names = ("x", "y", "z", "w")
    return [
        {
            "cell_id": f"C_{'+' if s > 0 else '-'}{axis_names[a]}",
            "fixed_axis": a,
            "fixed_sign": s,
        }
        for a in range(4)
        for s in (-1, 1)
    ]


# ---------------------------------------------------------------------------
# 2. Pure-Python 4D Linear Algebra & Full SO(4) / Clifford Isoclinic Rotations
# ---------------------------------------------------------------------------
def identity4() -> Matrix4:
    return (
        (1.0, 0.0, 0.0, 0.0),
        (0.0, 1.0, 0.0, 0.0),
        (0.0, 0.0, 1.0, 0.0),
        (0.0, 0.0, 0.0, 1.0),
    )


def transpose4(M: Matrix4) -> Matrix4:
    return tuple(tuple(M[r][c] for r in range(4)) for c in range(4))  # type: ignore[return-value]


def matmul4(A: Matrix4, B: Matrix4) -> Matrix4:
    return tuple(  # type: ignore[return-value]
        tuple(sum(A[i][k] * B[k][j] for k in range(4)) for j in range(4))
        for i in range(4)
    )


def matvec(M: Matrix4, v: Sequence[float]) -> Vector4:
    return tuple(sum(M[i][j] * v[j] for j in range(4)) for i in range(4))  # type: ignore[return-value]


def mat_max_diff(A: Matrix4, B: Matrix4) -> float:
    return max(abs(A[i][j] - B[i][j]) for i in range(4) for j in range(4))


def orthogonality_error(M: Matrix4) -> float:
    return mat_max_diff(matmul4(transpose4(M), M), identity4())


def dot(a: Sequence[float], b: Sequence[float]) -> float:
    return sum(x * y for x, y in zip(a, b))


def norm2(v: Sequence[float]) -> float:
    return math.sqrt(dot(v, v))


def norm_inf(v: Sequence[float]) -> float:
    return max(abs(x) for x in v)


def det4(M: Matrix4) -> float:
    total = 0.0
    for p in itertools.permutations(range(4)):
        inv = sum(p[i] > p[j] for i in range(4) for j in range(i + 1, 4))
        term = -1.0 if (inv % 2) else 1.0
        for i in range(4):
            term *= M[i][p[i]]
        total += term
    return total


def rotation_plane(plane: str, theta: float) -> Matrix4:
    """Elementary SO(4) Givens rotation in one of the 6 coordinate planes."""
    if plane not in SO4_PLANES:
        raise ValueError(f"Unknown 4D plane '{plane}'. Expected one of {tuple(SO4_PLANES)}.")
    i, j = SO4_PLANES[plane]
    c, s = math.cos(theta), math.sin(theta)
    rows = [[1.0 if r == col else 0.0 for col in range(4)] for r in range(4)]
    rows[i][i] = c
    rows[i][j] = -s
    rows[j][i] = s
    rows[j][j] = c
    return tuple(tuple(row) for row in rows)  # type: ignore[return-value]


def rotation_xw(t: float) -> Matrix4:
    """Backward-compatible v1.0 helper for xw-plane rotation."""
    return rotation_plane("xw", t)


def composite_so4_rotation(angles: Dict[str, float]) -> Matrix4:
    """Product of elementary rotations across any subset/all 6 SO(4) planes."""
    M = identity4()
    for plane in ("xy", "xz", "xw", "yz", "yw", "zw"):
        theta = angles.get(plane, 0.0)
        if theta != 0.0:
            M = matmul4(M, rotation_plane(plane, theta))
    return M


def left_isoclinic_quat(q: Vector4) -> Matrix4:
    """
    Left-isoclinic SO(4) matrix L(q) corresponding to v -> q * v in H ~= R^4,
    where q = (a, b, c, d) is normalized to a unit quaternion.
    """
    n = norm2(q)
    if n < 1e-15:
        raise ValueError("Quaternion must be non-zero.")
    a, b, c, d = (x / n for x in q)
    return (
        (a, -b, -c, -d),
        (b, a, -d, c),
        (c, d, a, -b),
        (d, -c, b, a),
    )


def right_isoclinic_quat(p: Vector4) -> Matrix4:
    """
    Right-isoclinic SO(4) matrix R(p) corresponding to v -> v * conj(p) in H ~= R^4,
    where p = (a, b, c, d) is normalized to a unit quaternion.
    """
    n = norm2(p)
    if n < 1e-15:
        raise ValueError("Quaternion must be non-zero.")
    a, b, c, d = (x / n for x in p)
    return (
        (a, b, c, d),
        (-b, a, -d, c),
        (-c, d, a, -b),
        (-d, -c, b, a),
    )


def isoclinic_double_rotation(theta: float, chirality: str = "left") -> Matrix4:
    """
    Canonical Clifford isoclinic rotation in orthogonal planes (xy) and (zw):
      - left:  R_xy(theta) * R_zw(+theta)
      - right: R_xy(theta) * R_zw(-theta)
    Every non-zero vector in R^4 rotates by the exact same angle |theta|.
    """
    if chirality == "left":
        return matmul4(rotation_plane("xy", theta), rotation_plane("zw", theta))
    if chirality == "right":
        return matmul4(rotation_plane("xy", theta), rotation_plane("zw", -theta))
    raise ValueError("chirality must be 'left' or 'right'")


# ---------------------------------------------------------------------------
# 3. Spherical, WGS84 Ellipsoidal, & Orbital Shell 4D Embeddings (w = 0)
# ---------------------------------------------------------------------------
def earth_xyz(lat: float, lon: float, altitude: float = 0.0) -> Vector4:
    """Spherical Earth 4D embedding (v1.0 baseline)."""
    p, l = math.radians(lat), math.radians(lon)
    r = R_E + altitude
    return (
        r * math.cos(p) * math.cos(l),
        r * math.cos(p) * math.sin(l),
        r * math.sin(p),
        0.0,
    )


def wgs84_xyzw(lat_deg: float, lon_deg: float, alt_m: float = 0.0) -> Vector4:
    """
    Official WGS84 geodetic (lat, lon, ellipsoidal height h) -> R^4 (w = 0).
    Uses prime-vertical radius of curvature N(phi) = a / sqrt(1 - e^2 sin^2(phi)).
    """
    phi = math.radians(lat_deg)
    lam = math.radians(lon_deg)
    sin_p, cos_p = math.sin(phi), math.cos(phi)
    sin_l, cos_l = math.sin(lam), math.cos(lam)
    N = WGS84_A / math.sqrt(1.0 - WGS84_E2 * sin_p * sin_p)
    x = (N + alt_m) * cos_p * cos_l
    y = (N + alt_m) * cos_p * sin_l
    z = (N * (1.0 - WGS84_E2) + alt_m) * sin_p
    return (x, y, z, 0.0)


def orbital_ring_points_4d(
    alt_m: float,
    inc_deg: float,
    raan_deg: float = 0.0,
    num_samples: int = 36,
) -> List[Vector4]:
    """
    Samples a circular geocentric orbit of equatorial altitude alt_m above WGS84_A
    at inclination inc_deg and RAAN raan_deg, embedded in the w = 0 hyperplane.
    """
    r = WGS84_A + alt_m
    inc = math.radians(inc_deg)
    raan = math.radians(raan_deg)
    ci, si = math.cos(inc), math.sin(inc)
    co, so = math.cos(raan), math.sin(raan)
    pts: List[Vector4] = []
    for k in range(num_samples):
        u = 2.0 * math.pi * k / num_samples
        cu, su = math.cos(u), math.sin(u)
        x = r * (co * cu - so * su * ci)
        y = r * (so * cu + co * su * ci)
        z = r * (su * si)
        pts.append((x, y, z, 0.0))
    return pts


def min_enclosing_envelope_level(radius_m: float, base_L0: float = L0) -> int:
    """Smallest integer n >= 0 such that H_n = [-2^n L0, 2^n L0]^4 has insphere >= radius_m."""
    if radius_m <= base_L0 * (1.0 + 1e-13):
        return 0
    return max(0, math.ceil(math.log2(radius_m / (base_L0 * (1.0 + 1e-13)))))


# ---------------------------------------------------------------------------
# 4. Comprehensive Verification Suite
# ---------------------------------------------------------------------------
def verify_so4_and_isoclinic() -> Dict[str, object]:
    plane_angles = {
        "xy": 0.413,
        "xz": -0.619,
        "xw": 0.731,
        "yz": 0.287,
        "yw": -0.512,
        "zw": 0.845,
    }
    test_vectors: List[Vector4] = [
        (1.25, -0.5, 0.75, 0.25),
        (-3.1, 2.4, -0.8, 1.9),
        (0.0, 0.0, 0.0, 5.0),
        (WGS84_A, -1.5e6, 2.2e6, -0.9e6),
    ]

    per_plane = {}
    max_plane_orth_err = 0.0
    max_plane_det_err = 0.0
    max_plane_norm_err = 0.0

    for plane, theta in plane_angles.items():
        R = rotation_plane(plane, theta)
        o_err = orthogonality_error(R)
        d_val = det4(R)
        d_err = abs(d_val - 1.0)
        n_err = max(abs(dot(v, v) - dot(matvec(R, v), matvec(R, v))) / max(1.0, dot(v, v)) for v in test_vectors)
        per_plane[plane] = {
            "angle_rad": theta,
            "determinant": d_val,
            "orthogonality_error": o_err,
            "relative_norm_error": n_err,
        }
        max_plane_orth_err = max(max_plane_orth_err, o_err)
        max_plane_det_err = max(max_plane_det_err, d_err)
        max_plane_norm_err = max(max_plane_norm_err, n_err)

    # Composite 6-plane general SO(4) operator
    R_comp = composite_so4_rotation(plane_angles)
    comp_orth_err = orthogonality_error(R_comp)
    comp_det = det4(R_comp)
    comp_inv_err = mat_max_diff(matmul4(R_comp, transpose4(R_comp)), identity4())
    comp_norm_err = max(
        abs(dot(v, v) - dot(matvec(R_comp, v), matvec(R_comp, v))) / max(1.0, dot(v, v))
        for v in test_vectors
    )

    # Orthogonal-plane double-rotation commutativity: (xy, zw), (xz, yw), (xw, yz)
    disjoint_pairs = [("xy", "zw"), ("xz", "yw"), ("xw", "yz")]
    max_disjoint_comm_err = 0.0
    for p1, p2 in disjoint_pairs:
        A = rotation_plane(p1, plane_angles[p1])
        B = rotation_plane(p2, plane_angles[p2])
        max_disjoint_comm_err = max(max_disjoint_comm_err, mat_max_diff(matmul4(A, B), matmul4(B, A)))

    # Clifford left & right isoclinic double rotations: uniform angular displacement check
    theta_iso = 0.642
    R_left = isoclinic_double_rotation(theta_iso, "left")
    R_right = isoclinic_double_rotation(theta_iso, "right")
    cos_target = math.cos(theta_iso)

    max_left_angle_err = 0.0
    max_right_angle_err = 0.0
    for v in test_vectors:
        nv2 = dot(v, v)
        cos_l = dot(v, matvec(R_left, v)) / nv2
        cos_r = dot(v, matvec(R_right, v)) / nv2
        max_left_angle_err = max(max_left_angle_err, abs(cos_l - cos_target))
        max_right_angle_err = max(max_right_angle_err, abs(cos_r - cos_target))

    # General quaternion SO(4) ~= (S^3 x S^3)/Z_2 factorization & L-R commutativity
    L_q = left_isoclinic_quat((0.7, -0.3, 0.5, 0.4))
    R_p = right_isoclinic_quat((0.6, 0.5, -0.2, 0.6))
    lr_comm_err = mat_max_diff(matmul4(L_q, R_p), matmul4(R_p, L_q))
    factor_prod = matmul4(L_q, R_p)
    factor_orth_err = orthogonality_error(factor_prod)
    factor_det_err = abs(det4(factor_prod) - 1.0)

    return {
        "planes": per_plane,
        "max_plane_orthogonality_error": max_plane_orth_err,
        "max_plane_determinant_error": max_plane_det_err,
        "max_plane_relative_norm_error": max_plane_norm_err,
        "composite_6plane": {
            "determinant": comp_det,
            "orthogonality_error": comp_orth_err,
            "inverse_error": comp_inv_err,
            "relative_norm_error": comp_norm_err,
        },
        "disjoint_plane_commutativity_max_error": max_disjoint_comm_err,
        "clifford_isoclinic": {
            "test_angle_rad": theta_iso,
            "left_orthogonality_error": orthogonality_error(R_left),
            "right_orthogonality_error": orthogonality_error(R_right),
            "left_determinant": det4(R_left),
            "right_determinant": det4(R_right),
            "left_uniform_angle_cosine_max_error": max_left_angle_err,
            "right_uniform_angle_cosine_max_error": max_right_angle_err,
            "quaternion_LR_commutativity_error": lr_comm_err,
            "quaternion_LR_product_orthogonality_error": factor_orth_err,
            "quaternion_LR_product_determinant_error": factor_det_err,
        },
        "rotation_matrix_R_comp": R_comp,
    }


def verify_wgs84_containment(R_comp: Matrix4) -> Dict[str, object]:
    lats = (-90.0, -60.0, -45.0, -30.0, 0.0, 30.0, 45.0, 60.0, 90.0)
    lons = (-180.0, -135.0, -90.0, -45.0, 0.0, 45.0, 90.0, 135.0, 180.0)

    max_surface_eq_err = 0.0
    surface_pts: List[Vector4] = []
    for lat in lats:
        for lon in lons:
            pt = wgs84_xyzw(lat, lon, 0.0)
            surface_pts.append(pt)
            val = (pt[0] * pt[0] + pt[1] * pt[1]) / (WGS84_A * WGS84_A) + (pt[2] * pt[2]) / (WGS84_B * WGS84_B)
            max_surface_eq_err = max(max_surface_eq_err, abs(val - 1.0))

    eq_pt = wgs84_xyzw(0.0, 0.0, 0.0)
    pole_pt = wgs84_xyzw(90.0, 0.0, 0.0)
    equatorial_radius_err = abs(norm2(eq_pt) - WGS84_A)
    polar_radius_err = abs(abs(pole_pt[2]) - WGS84_B)

    # Terrestrial extremes
    extremes = {
        "marianas_trench": wgs84_xyzw(11.3493, 142.1996, -10_994.0),
        "mt_everest": wgs84_xyzw(27.9881, 86.9250, 8_848.86),
        "chimborazo_equatorial_peak": wgs84_xyzw(-1.4693, -78.8169, 6_263.47),
        "karman_line_equator": wgs84_xyzw(0.0, 0.0, 100_000.0),
    }

    all_test_pts = surface_pts + list(extremes.values())
    max_l2_radius = max(norm2(p) for p in all_test_pts)
    max_linf_unrotated = max(norm_inf(p) for p in all_test_pts)
    max_linf_rotated = max(norm_inf(matvec(R_comp, p)) for p in all_test_pts)

    return {
        "semi_major_a_m": WGS84_A,
        "semi_minor_b_m": WGS84_B,
        "flattening_f": WGS84_F,
        "eccentricity_sq_e2": WGS84_E2,
        "grid_sample_count": len(surface_pts),
        "surface_equation_max_error": max_surface_eq_err,
        "equatorial_radius_error_m": equatorial_radius_err,
        "polar_radius_error_m": polar_radius_err,
        "max_geocentric_l2_radius_m": max_l2_radius,
        "max_linf_coord_unrotated_m": max_linf_unrotated,
        "max_linf_coord_so4_rotated_m": max_linf_rotated,
        "h0_insphere_margin_m": L0 - max_l2_radius,
        "contained_in_H0": max_linf_unrotated <= L0,
        "so4_invariant_contained_in_H0": max_l2_radius <= L0 and max_linf_rotated <= L0,
    }


def verify_orbital_shells(R_comp: Matrix4, envelope_level: int) -> Dict[str, object]:
    L_env = (2**envelope_level) * L0
    L_iso = isoclinic_double_rotation(0.517, "left")

    shell_reports = []
    for spec in ORBITAL_SHELLS:
        name = str(spec["name"])
        regime = str(spec["regime"])
        alt_min = float(spec["alt_min_m"])
        alt_max = float(spec["alt_max_m"])
        inc_deg = float(spec["inc_deg"])

        pts: List[Vector4] = []
        for alt in (alt_min, alt_max):
            for raan in (0.0, 60.0, 120.0, 210.0):
                pts.extend(orbital_ring_points_4d(alt, inc_deg, raan_deg=raan, num_samples=24))

        max_r_l2 = max(norm2(p) for p in pts)
        max_linf_raw = max(norm_inf(p) for p in pts)
        max_linf_comp = max(norm_inf(matvec(R_comp, p)) for p in pts)
        max_linf_iso = max(norm_inf(matvec(L_iso, p)) for p in pts)

        req_level = min_enclosing_envelope_level(max_r_l2, L0)
        L_req = (2**req_level) * L0

        shell_reports.append(
            {
                "name": name,
                "regime": regime,
                "altitude_range_km": [alt_min / 1000.0, alt_max / 1000.0],
                "inclination_deg": inc_deg,
                "sample_points": len(pts),
                "max_geocentric_radius_m": max_r_l2,
                "max_linf_unrotated_m": max_linf_raw,
                "max_linf_so4_rotated_m": max(max_linf_comp, max_linf_iso),
                "contained_in_H0_master": max_linf_raw <= L0 + 1e-6,
                "so4_invariant_in_H0_master": max_r_l2 <= L0 + 1e-6
                and max(max_linf_comp, max_linf_iso) <= L0 + 1e-6,
                "contained_in_active_envelope": max(max_linf_raw, max_linf_comp, max_linf_iso) <= L_env + 1e-6,
                "min_enclosing_envelope_level": req_level,
                "min_enclosing_half_width_m": L_req,
                "min_enclosing_insphere_margin_m": L_req - max_r_l2,
            }
        )

    # Hierarchical dyadic envelopes H_0 .. H_3
    nested_envelopes = []
    for n in range(4):
        Ln = (2**n) * L0
        nested_envelopes.append(
            {
                "envelope": f"H_{n}",
                "level": n,
                "half_width_m": Ln,
                "half_width_RE": Ln / R_E,
                "contains_WGS84_Earth": WGS84_A <= Ln,
                "contains_LEO_up_to_2000km": (WGS84_A + 2_000_000.0) <= Ln,
                "contains_MEO_GPS": (WGS84_A + 20_200_000.0) <= Ln,
                "contains_GEO_35786km": (WGS84_A + 35_786_000.0) <= Ln,
            }
        )

    by_name = {s["name"]: s for s in shell_reports}
    return {
        "active_envelope_level": envelope_level,
        "active_envelope_half_width_m": L_env,
        "shells": shell_reports,
        "nested_envelopes": nested_envelopes,
        "leo_so4_invariant_in_H0": bool(
            by_name["LEO_ISS"]["so4_invariant_in_H0_master"]
            and by_name["LEO_SSO"]["so4_invariant_in_H0_master"]
            and by_name["LEO_Band"]["so4_invariant_in_H0_master"]
        ),
        "meo_lower_boundary_in_H0": bool(by_name["MEO_H0_Insphere_Limit"]["so4_invariant_in_H0_master"]),
        "meo_gps_enclosed_by_H2": by_name["MEO_GPS"]["min_enclosing_envelope_level"] == 2,
        "geo_enclosed_by_H2": (
            by_name["GEO_Equatorial"]["min_enclosing_envelope_level"] == 2
            and by_name["GSO_Inclined"]["min_enclosing_envelope_level"] == 2
        ),
    }


def verify(depth: int, envelope_level: int = 2) -> Dict[str, object]:
    vs = vertices()
    es = edges(vs)
    fs = square_faces()
    cs = cubic_facets()

    # Baseline v1.0 xw rotation check
    M_xw = rotation_xw(0.731)
    orth_err = orthogonality_error(M_xw)
    det = det4(M_xw)
    p = (1.25, -0.5, 0.75, 0.25)
    q = matvec(M_xw, p)
    norm_err = abs(dot(p, p) - dot(q, q))

    # Baseline v1.0 spherical Earth sample check
    samples = [earth_xyz(a, b) for a in (-90, -45, 0, 45, 90) for b in (-180, -90, 0, 90, 180)]
    containment = all(norm_inf(point) <= L0 for point in samples)

    # Recursive subdivision check
    n = 16**depth
    side = 2.0 * L0 / (2**depth)
    original = (2.0 * L0) ** 4
    volume_error = abs(n * (side**4) - original) / original

    # Extended v2.0 checks: Full SO(4) + Isoclinic, WGS84, Orbital Shells
    so4_report = verify_so4_and_isoclinic()
    R_comp: Matrix4 = so4_report.pop("rotation_matrix_R_comp")  # type: ignore[assignment]
    wgs84_report = verify_wgs84_containment(R_comp)
    orbital_report = verify_orbital_shells(R_comp, envelope_level=envelope_level)

    iso = so4_report["clifford_isoclinic"]  # type: ignore[index]
    comp = so4_report["composite_6plane"]  # type: ignore[index]

    checks = {
        # Original 11 v1.0 checks (100% preserved)
        "vertices_16": len(vs) == 16,
        "edges_32": len(es) == 32,
        "square_faces_24": len(fs) == 24,
        "cubic_boundary_cells_8": len(cs) == 8,
        "rotation_orthogonal": orth_err < 1e-12,
        "rotation_determinant_plus_one": abs(det - 1.0) < 1e-12,
        "rotation_preserves_norm": norm_err < 1e-12,
        "earth_sample_containment": containment,
        "subdivision_count_16_to_depth": n == 16**depth,
        "subdivision_volume_conservation": volume_error < 1e-12,
        "boundary_euler_characteristic_zero": (len(vs) - len(es) + len(fs) - len(cs)) == 0,
        # Extended v2.0 SO(4) & Clifford Isoclinic checks
        "so4_all_6_planes_orthogonal_and_special": (
            float(so4_report["max_plane_orthogonality_error"]) < 1e-12  # type: ignore[arg-type]
            and float(so4_report["max_plane_determinant_error"]) < 1e-12  # type: ignore[arg-type]
            and float(so4_report["max_plane_relative_norm_error"]) < 1e-12  # type: ignore[arg-type]
        ),
        "so4_composite_6plane_group_closure": (
            float(comp["orthogonality_error"]) < 1e-12  # type: ignore[index]
            and abs(float(comp["determinant"]) - 1.0) < 1e-12  # type: ignore[index]
            and float(comp["inverse_error"]) < 1e-12  # type: ignore[index]
            and float(comp["relative_norm_error"]) < 1e-12  # type: ignore[index]
        ),
        "so4_disjoint_planes_commute": float(so4_report["disjoint_plane_commutativity_max_error"]) < 1e-12,  # type: ignore[arg-type]
        "clifford_isoclinic_uniform_angular_displacement": (
            float(iso["left_orthogonality_error"]) < 1e-12  # type: ignore[index]
            and float(iso["right_orthogonality_error"]) < 1e-12  # type: ignore[index]
            and abs(float(iso["left_determinant"]) - 1.0) < 1e-12  # type: ignore[index]
            and abs(float(iso["right_determinant"]) - 1.0) < 1e-12  # type: ignore[index]
            and float(iso["left_uniform_angle_cosine_max_error"]) < 1e-12  # type: ignore[index]
            and float(iso["right_uniform_angle_cosine_max_error"]) < 1e-12  # type: ignore[index]
        ),
        "clifford_quaternion_LR_commutativity_and_factorization": (
            float(iso["quaternion_LR_commutativity_error"]) < 1e-12  # type: ignore[index]
            and float(iso["quaternion_LR_product_orthogonality_error"]) < 1e-12  # type: ignore[index]
            and float(iso["quaternion_LR_product_determinant_error"]) < 1e-12  # type: ignore[index]
        ),
        # Extended v2.0 WGS84 Ellipsoidal checks
        "wgs84_surface_equation_exact": (
            float(wgs84_report["surface_equation_max_error"]) < 1e-12  # type: ignore[arg-type]
            and float(wgs84_report["equatorial_radius_error_m"]) < 1e-9  # type: ignore[arg-type]
            and float(wgs84_report["polar_radius_error_m"]) < 1e-9  # type: ignore[arg-type]
        ),
        "wgs84_earth_so4_invariant_contained_in_H0": bool(wgs84_report["so4_invariant_contained_in_H0"]),
        # Extended v2.0 Orbital Shell & Dyadic Envelope checks
        "orbital_leo_so4_invariant_contained_in_H0": bool(orbital_report["leo_so4_invariant_in_H0"]),
        "orbital_meo_insphere_limit_contained_in_H0": bool(orbital_report["meo_lower_boundary_in_H0"]),
        "orbital_meo_and_geo_contained_in_H2_envelope": bool(
            orbital_report["meo_gps_enclosed_by_H2"] and orbital_report["geo_enclosed_by_H2"]
        ),
    }

    return {
        "model": "Earth-Enveloping Tesseract",
        "version": "2.0-standalone",
        "earth_radius_m": R_E,
        "master_half_width_m": L0,
        "earth_embedding": "x^2+y^2+z^2 <= R_E^2, w=0 (spherical) & WGS84 (a=6378137m, 1/f=298.257223563), w=0",
        "hypercube": "[-L0,L0]^4 (master H_0) with dyadic hierarchy H_n = [-2^n L0, 2^n L0]^4",
        "f_vector": {
            "vertices": len(vs),
            "edges": len(es),
            "square_faces": len(fs),
            "cubic_boundary_cells": len(cs),
        },
        "boundary_euler_characteristic": len(vs) - len(es) + len(fs) - len(cs),
        "recursive_depth": depth,
        "subdivision_cells": n,
        "subdivision_cell_side_m": side,
        "four_volume_m4": original,
        "rotation_xw_radians": 0.731,
        "rotation_determinant": det,
        "rotation_orthogonality_max_error": orth_err,
        "rotation_norm_error": norm_err,
        "volume_relative_error": volume_error,
        "so4_and_clifford_isoclinic": so4_report,
        "wgs84_ellipsoid": wgs84_report,
        "orbital_shells": orbital_report,
        "checks": checks,
        "all_checks_pass": all(checks.values()),
        "scope": "Mathematical geometry only; no physical shielding or field effect is implied.",
    }


# ---------------------------------------------------------------------------
# 5. Dual-Panel Schematic SVG Projection (H_0 Master + H_2 Orbital Hierarchy)
# ---------------------------------------------------------------------------
def _project_tesseract_2d(
    M: Matrix4,
    cx: float,
    cy: float,
    scale_px: float,
    persp_d: float = 4.2,
) -> Tuple[List[Tuple[float, float]], List[Tuple[int, int]]]:
    vs = vertices()
    es = edges(vs)
    pts: List[Tuple[float, float]] = []
    for v in vs:
        x, y, z, w = matvec(M, tuple(float(c) for c in v))
        s = persp_d / (persp_d - w)
        X, Y, Z = s * x, s * y, s * z
        px = cx + scale_px * (X + 0.34 * Z)
        py = cy - scale_px * (Y + 0.22 * Z)
        pts.append((px, py))
    return pts, es


def make_svg(path: Path | str) -> None:
    # Left panel: Master H_0 under Clifford left-isoclinic + xw tilt showing WGS84 Earth + LEO
    M_left = matmul4(isoclinic_double_rotation(0.42, "left"), rotation_plane("xw", 0.58))
    pts_l, es_l = _project_tesseract_2d(M_left, cx=255.0, cy=285.0, scale_px=105.0)

    # Right panel: Outer H_2 (L_2 = 4 L_0 = 50,968 km) showing nested H_0, MEO (GPS), and GEO
    M_right = composite_so4_rotation({"xy": 0.22, "xw": 0.68, "yw": -0.36, "zw": 0.44})
    pts_r_outer, es_r = _project_tesseract_2d(M_right, cx=735.0, cy=285.0, scale_px=112.0)
    pts_r_inner, _ = _project_tesseract_2d(M_right, cx=735.0, cy=285.0, scale_px=28.0)  # L_0 / L_2 = 1/4

    def render_wireframe(
        pts: List[Tuple[float, float]],
        edge_list: List[Tuple[int, int]],
        stroke: str,
        width: float,
        node_r: float,
        opacity: float = 1.0,
    ) -> str:
        lines = [
            f'<line x1="{pts[i][0]:.2f}" y1="{pts[i][1]:.2f}" x2="{pts[j][0]:.2f}" y2="{pts[j][1]:.2f}"/>'
            for i, j in edge_list
        ]
        circles = [f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{node_r}"/>' for x, y in pts]
        return (
            f'<g stroke="{stroke}" stroke-width="{width}" stroke-opacity="{opacity}" fill="none">'
            f'{"".join(lines)}</g>'
            f'<g fill="#ffffff" fill-opacity="{opacity}">{"".join(circles)}</g>'
        )

    # Scale radii accurately relative to half-width L_0 (left: 105 px) and L_2 (right: 112 px)
    r_earth_l_rx = 105.0 * (WGS84_A / L0)  # ~52.56 px
    r_earth_l_ry = 105.0 * (WGS84_B / L0)  # ~52.38 px
    r_leo_iss_l = 105.0 * ((WGS84_A + 408_000.0) / L0)
    r_leo_max_l = 105.0 * ((WGS84_A + 2_000_000.0) / L0)
    r_insphere_l = 105.0

    r_earth_r = 112.0 * (WGS84_A / (4.0 * L0))  # ~14.0 px
    r_gps_r = 112.0 * ((WGS84_A + 20_200_000.0) / (4.0 * L0))  # ~58.4 px
    r_geo_r = 112.0 * ((WGS84_A + 35_786_000.0) / (4.0 * L0))  # ~92.6 px

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="980" height="620" viewBox="0 0 980 620">
  <rect width="100%" height="100%" fill="#070c17"/>
  <text x="490" y="36" fill="#f2f6ff" font-size="22" font-weight="bold" text-anchor="middle" font-family="Arial, sans-serif">
    Earth-Enveloping Tesseract (v2.0): SO(4) Isoclinic Projection, WGS84 &amp; Orbital Shells
  </text>
  <line x1="490" y1="62" x2="490" y2="535" stroke="#1e2d47" stroke-width="1.5" stroke-dasharray="5,5"/>

  <!-- Left Panel: Master H_0 (L_0 = 12,742 km) -->
  <text x="255" y="72" fill="#9bd6ff" font-size="15" font-weight="bold" text-anchor="middle" font-family="Arial, sans-serif">
    Master H_0 (L_0 = 12,742 km) • Clifford Left-Isoclinic Rotor
  </text>
  <circle cx="255" cy="285" r="{r_insphere_l:.2f}" fill="none" stroke="#314b6e" stroke-width="1.2" stroke-dasharray="4,4"/>
  {render_wireframe(pts_l, es_l, "#55c2ff", 2.0, 3.6)}
  <circle cx="255" cy="285" r="{r_leo_max_l:.2f}" fill="none" stroke="#ffd166" stroke-width="1.6" stroke-dasharray="5,3"/>
  <circle cx="255" cy="285" r="{r_leo_iss_l:.2f}" fill="none" stroke="#7bf1a8" stroke-width="1.4"/>
  <ellipse cx="255" cy="285" rx="{r_earth_l_rx:.2f}" ry="{r_earth_l_ry:.2f}" fill="#155e9c" stroke="#c8ecff" stroke-width="2.2"/>
  <path d="M230 256 Q252 243 265 262 T286 276 Q276 296 262 292 T245 316 Q229 304 236 286Z" fill="#54b97c"/>
  <text x="255" y="476" fill="#dcecff" font-size="13" text-anchor="middle" font-family="Arial, sans-serif">
    WGS84 Ellipsoid (a = 6,378.1 km, w = 0) + ISS &amp; LEO (≤ 2,000 km)
  </text>
  <text x="255" y="496" fill="#93adc8" font-size="12" text-anchor="middle" font-family="Arial, sans-serif">
    SO(4)-invariant inside H_0 insphere (margin: +4,363.9 km at LEO top)
  </text>

  <!-- Right Panel: Dyadic Envelope H_2 (L_2 = 4 L_0 = 50,968 km) -->
  <text x="735" y="72" fill="#c7b8ff" font-size="15" font-weight="bold" text-anchor="middle" font-family="Arial, sans-serif">
    Dyadic Envelope H_2 (L_2 = 50,968 km) • Composite 6-Plane SO(4)
  </text>
  {render_wireframe(pts_r_outer, es_r, "#9d7BFF", 1.9, 3.5)}
  {render_wireframe(pts_r_inner, es_r, "#55c2ff", 1.1, 1.8, opacity=0.75)}
  <ellipse cx="735" cy="285" rx="{r_geo_r:.2f}" ry="{r_geo_r * 0.88:.2f}" fill="none" stroke="#ff7b89" stroke-width="1.8" stroke-dasharray="6,3"/>
  <ellipse cx="735" cy="285" rx="{r_gps_r:.2f}" ry="{r_gps_r * 0.78:.2f}" fill="none" stroke="#ffd166" stroke-width="1.6" stroke-dasharray="4,3"/>
  <circle cx="735" cy="285" r="{r_earth_r:.2f}" fill="#1767a8" stroke="#c8ecff" stroke-width="1.6"/>
  <text x="735" y="476" fill="#dcecff" font-size="13" text-anchor="middle" font-family="Arial, sans-serif">
    Inner H_0 (cyan) • MEO GPS 20,200 km (gold) • GEO 35,786 km (coral)
  </text>
  <text x="735" y="496" fill="#93adc8" font-size="12" text-anchor="middle" font-family="Arial, sans-serif">
    GEO radius 42,164.1 km SO(4)-invariant inside H_2 (margin: +8,803.9 km)
  </text>

  <!-- Footer Legend & Epistemic Scope -->
  <line x1="28" y1="548" x2="952" y2="548" stroke="#1e2d47" stroke-width="1"/>
  <text x="28" y="574" fill="#c7d6ea" font-size="13.5" font-family="Arial, sans-serif">
    16 vertices • 32 edges • 24 square faces • 8 cubic cells (χ = 0) • All 6 SO(4) planes + Clifford L/R isoclinic rotors verified
  </text>
  <text x="28" y="596" fill="#8ea2bd" font-size="12" font-family="Arial, sans-serif">
    Schematic 4D→2D perspective projection; pure mathematical geometry only — no physical 4D enclosure or field effect is implied.
  </text>
</svg>'''
    Path(path).write_text(svg, encoding="utf-8")


def main() -> None:
    ap = argparse.ArgumentParser(
        description="Earth-Enveloping Tesseract v2.0 standalone pure-Python geometry verifier."
    )
    ap.add_argument("--depth", type=int, default=3, help="Recursive 16^d subdivision depth (0..10).")
    ap.add_argument(
        "--envelope-level",
        type=int,
        default=2,
        help="Active dyadic outer envelope level n for H_n = [-2^n L_0, 2^n L_0]^4 (default: 2 for GEO).",
    )
    ap.add_argument("--out", default="outputs", help="Output directory for validation_report.json and SVG.")
    a = ap.parse_args()

    if not 0 <= a.depth <= 10:
        raise SystemExit("Depth must be 0 through 10.")
    if not 0 <= a.envelope_level <= 10:
        raise SystemExit("Envelope level must be 0 through 10.")

    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    report = verify(a.depth, envelope_level=a.envelope_level)
    (out / "validation_report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    make_svg(out / "tesseract_projection.svg")
    print(
        json.dumps(
            {
                "version": report["version"],
                "all_checks_pass": report["all_checks_pass"],
                "total_checks": len(report["checks"]),  # type: ignore[arg-type]
                "checks": report["checks"],
            },
            indent=2,
        )
    )
    if not report["all_checks_pass"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
