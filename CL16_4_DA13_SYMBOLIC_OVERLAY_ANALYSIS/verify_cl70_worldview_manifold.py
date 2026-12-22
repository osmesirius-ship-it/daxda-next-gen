#!/usr/bin/env python3
# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
Decisive 10,000-Rotor Spin(7) Transformation-Invariance Verification for Euclidean Cl(7,0).
Uses the production 128-blade Cl(7,0) multiplication table from daxda_guard.core.

Tests performed:
1. All 49 generator anticommutation relations: e_A e_B + e_B e_A = 2 * delta_AB.
2. Oriented Clifford bivector construction: B = v ^ u, u = (1/sqrt(7)) * sum(e_A).
3. Side-by-side 10,000-rotor Spin(7) transformation-invariance experiment:
   - Legacy coordinate-difference metric (recomputing |v'_A - v'_B| after rotation):
     EXPECTED TO FAIL Spin(7) invariance (only permutation-invariant).
   - Corrected geometric grade-norm metric:
     H_geo(Psi) = tanh(sqrt(sum_{k=1..7} w_k <Psi_k Psi_k~>_0))
     tested on both 7-worldview states (grades 1+2) AND general full-grade multivectors
     (grades 0..7) across 10,000 random normalized Spin(7) rotors.
"""

import hashlib
import json
import math
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

DAXDA_ROOT = Path("/Users/user/daxda next gen/DAXDA-NEXTGEN/daxda-next-gen")
sys.path.insert(0, str(DAXDA_ROOT))

from daxda_guard.core import DAXDAGuardCore  # noqa: E402

WORLDVIEW_BASIS = [
    (1, "Dharmic", "Cosmic Order & Righteous Action"),
    (2, "Abrahamic", "Covenant, Law & Mercy"),
    (3, "Daoist/Eastern", "Natural Balance & Non-Striving"),
    (4, "Classical/Hellenic", "Reason, Virtue & Geometry"),
    (5, "Indigenous/Earth", "Ecological Interconnectedness"),
    (6, "Humanist/Rational", "Empirical Inquiry & Agency"),
    (7, "Universal Negentropic", "Universal Coherence"),
]

# Precomputed grade masks and reversion signs for 128 blades of Cl(7,0)
GRADES = np.array([i.bit_count() for i in range(128)], dtype=np.int32)
REV_SIGNS = np.array(
    [-1.0 if ((k * (k - 1)) // 2) % 2 == 1 else 1.0 for k in GRADES],
    dtype=np.float64,
)
GRADE_MASKS = {k: (GRADES == k) for k in range(8)}
VEC_INDICES = np.array([1 << i for i in range(7)], dtype=np.int32)


def build_mul_tables(core: DAXDAGuardCore) -> tuple[np.ndarray, np.ndarray]:
    """Extract bit-exact 128x128 blade & sign tables from DAXDAGuardCore."""
    blade = np.zeros((128, 128), dtype=np.int32)
    sign = np.zeros((128, 128), dtype=np.float64)
    for i in range(128):
        for j in range(128):
            idx, s = core.blade_mul_lookup(i, j)
            blade[i, j] = idx
            sign[i, j] = s
    return blade, sign


def build_left_mul_operator(mv: np.ndarray, blade: np.ndarray, sign: np.ndarray) -> np.ndarray:
    """Build 128x128 matrix L(mv) such that L(mv) @ x == mv * x in Cl(7,0)."""
    # For each output k = blade[i, j], L[k, j] += mv[i] * sign[i, j]
    # Because i ^ j = k  <=>  i = k ^ j, each (k, j) has a unique i = k ^ j!
    j_idx = np.arange(128, dtype=np.int32)[None, :]
    k_idx = np.arange(128, dtype=np.int32)[:, None]
    i_idx = k_idx ^ j_idx
    return mv[i_idx] * sign[i_idx, j_idx]


def cl70_mul_batch(a: np.ndarray, b: np.ndarray, sign: np.ndarray) -> np.ndarray:
    """Vectorized batch Clifford product for arrays of shape (N, 128) -> (N, 128)."""
    # out[:, k] = sum_j a[:, k^j] * b[:, j] * sign[k^j, j]
    # Using chunked einsum / matrix ops via index table (k^j)
    j_idx = np.arange(128, dtype=np.int32)[None, :]
    k_idx = np.arange(128, dtype=np.int32)[:, None]
    i_idx = k_idx ^ j_idx  # shape (128, 128)
    s_kj = sign[i_idx, j_idx]  # shape (128, 128)
    # a[:, i_idx] has shape (N, 128, 128) -> multiply by b[:, None, :] * s_kj[None, :, :]
    return np.einsum("nkj,nj,kj->nk", a[:, i_idx], b, s_kj, optimize=True)


def cl70_wedge_single(a: np.ndarray, b: np.ndarray, blade: np.ndarray, sign: np.ndarray) -> np.ndarray:
    """Outer (wedge) product of two 128-blade multivectors."""
    out = np.zeros(128, dtype=np.float64)
    for i in np.nonzero(a)[0]:
        for j in np.nonzero(b)[0]:
            if (i & j) == 0:
                out[blade[i, j]] += a[i] * b[j] * sign[i, j]
    return out


def verify_cl70_generators(core: DAXDAGuardCore) -> dict:
    """Verify e_A * e_B + e_B * e_A = 2 * delta_AB across all 7 generators."""
    passed = 0
    for a in range(7):
        bit_a = 1 << a
        for b in range(7):
            bit_b = 1 << b
            idx_ab, sign_ab = core.blade_mul_lookup(bit_a, bit_b)
            idx_ba, sign_ba = core.blade_mul_lookup(bit_b, bit_a)
            if a == b:
                if idx_ab == 0 and sign_ab == 1.0 and idx_ba == 0 and sign_ba == 1.0:
                    passed += 1
            else:
                if idx_ab == idx_ba and idx_ab == (bit_a | bit_b) and sign_ab == -sign_ba:
                    passed += 1
    return {
        "algebra": "Euclidean Clifford Algebra Cl(7,0) (INV-14 compliant)",
        "blade_dimensions": 128,
        "generator_anticommutation_checks": f"{passed}/49",
        "verified": passed == 49,
    }


def build_worldview_mv(v_coords: list[float], blade: np.ndarray, sign: np.ndarray) -> np.ndarray:
    """Build Psi = v + (v ^ u) where u = (1/sqrt(7)) * sum(e_A)."""
    v_mv = np.zeros(128, dtype=np.float64)
    v_mv[VEC_INDICES] = v_coords
    u_mv = np.zeros(128, dtype=np.float64)
    u_mv[VEC_INDICES] = 1.0 / math.sqrt(7.0)
    b_mv = cl70_wedge_single(v_mv, u_mv, blade, sign)
    return v_mv + b_mv


def h_geo_batch(psis: np.ndarray, grade_weights: dict[int, float]) -> np.ndarray:
    """
    Compute H_geo(Psi) = tanh(sqrt(sum_{k=1..7} w_k <Psi_k Psi_k~>_0)).
    In Euclidean Cl(7,0), <Psi_k Psi_k~>_0 = sum_{|I|=k} c_I^2 identically.
    """
    weighted_sum = np.zeros(psis.shape[0], dtype=np.float64)
    for k, w_k in grade_weights.items():
        if w_k != 0.0:
            weighted_sum += w_k * np.sum(psis[:, GRADE_MASKS[k]] ** 2, axis=1)
    return np.tanh(np.sqrt(weighted_sum))


def h_legacy_coord_diff_batch(v_coords: np.ndarray) -> np.ndarray:
    """Legacy coordinate-difference metric: tanh(sqrt(sum v_A^2 + sum_{A<B} |v_A - v_B|^2))."""
    v_sq = np.sum(v_coords ** 2, axis=1)
    diff = v_coords[:, :, None] - v_coords[:, None, :]
    tri_i, tri_j = np.triu_indices(7, k=1)
    b_sq = np.sum(np.abs(diff[:, tri_i, tri_j]) ** 2, axis=1)
    return np.tanh(np.sqrt(v_sq + b_sq))


def generate_random_spin7_rotors(
    n_rotors: int,
    sign: np.ndarray,
    rng: np.random.Generator,
    planes_per_rotor: int = 7,
) -> np.ndarray:
    """Generate n_rotors normalized Spin(7) rotors as products of random plane rotations."""
    planes = [(i, j) for i in range(7) for j in range(i + 1, 7)]
    rotors = np.zeros((n_rotors, 128), dtype=np.float64)
    rotors[:, 0] = 1.0

    # Precompute plane bivector blade indices and signs
    plane_idx = np.array([(1 << i) | (1 << j) for i, j in planes], dtype=np.int32)
    plane_sgn = np.array([sign[1 << i, 1 << j] for i, j in planes], dtype=np.float64)

    for _ in range(planes_per_rotor):
        choices = rng.integers(0, len(planes), size=n_rotors)
        thetas = rng.uniform(-math.pi, math.pi, size=n_rotors)
        step = np.zeros((n_rotors, 128), dtype=np.float64)
        step[:, 0] = np.cos(thetas / 2.0)
        step[np.arange(n_rotors), plane_idx[choices]] = -np.sin(thetas / 2.0) * plane_sgn[choices]
        rotors = cl70_mul_batch(step, rotors, sign)

    return rotors


def run_10000_rotor_experiment(
    core: DAXDAGuardCore,
    blade: np.ndarray,
    sign: np.ndarray,
    n_rotors: int = 10_000,
    batch_size: int = 500,
    seed: int = 20261204,
) -> dict:
    """Run the decisive 10,000-rotor Spin(7) invariance & falsification benchmark."""
    t0 = time.perf_counter()
    rng = np.random.default_rng(seed)

    # Fixed corpus of 4 multivector inputs:
    # 3 worldview states (grades 1+2) + 1 general full-grade multivector (grades 1..7)
    corpus_v = [
        [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0],
        [0.10, 0.25, 0.10, 0.15, 0.10, 0.45, 0.15],
        [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0],
    ]
    corpus_psis = [build_worldview_mv(v, blade, sign) for v in corpus_v]
    # Add a general full-grade multivector (grades 1..7 active)
    full_mv = rng.normal(0.0, 0.12, size=128)
    full_mv[0] = 0.0  # pure higher-grade state
    corpus_psis.append(full_mv)
    corpus_psis_arr = np.stack(corpus_psis, axis=0)  # (4, 128)

    weights = {1: 1.0, 2: 7.0, 3: 1.0, 4: 1.0, 5: 1.0, 6: 1.0, 7: 1.0}
    base_h_geo = h_geo_batch(corpus_psis_arr, weights)
    base_h_legacy = h_legacy_coord_diff_batch(np.array(corpus_v, dtype=np.float64))

    max_unitarity_err = 0.0
    max_h_geo_err_worldview = 0.0
    max_h_geo_err_full_mv = 0.0
    max_legacy_err = 0.0
    mean_legacy_err_sum = 0.0
    legacy_count = 0

    for start in range(0, n_rotors, batch_size):
        b = min(batch_size, n_rotors - start)
        r = generate_random_spin7_rotors(b, sign, rng, planes_per_rotor=7)
        r_rev = r * REV_SIGNS[None, :]

        # Verify rotor unitarity R R~ = 1
        rr_rev = cl70_mul_batch(r, r_rev, sign)
        unit_err = np.max(np.abs(rr_rev[:, 0] - 1.0) + np.sum(np.abs(rr_rev[:, 1:]), axis=1))
        max_unitarity_err = max(max_unitarity_err, float(unit_err))

        # Apply R Psi R~ to each corpus item
        for idx in range(4):
            psi_batch = np.broadcast_to(corpus_psis_arr[idx], (b, 128))
            psi_rot = cl70_mul_batch(cl70_mul_batch(r, psi_batch, sign), r_rev, sign)
            rot_h_geo = h_geo_batch(psi_rot, weights)
            err = float(np.max(np.abs(rot_h_geo - base_h_geo[idx])))
            if idx < 3:
                max_h_geo_err_worldview = max(max_h_geo_err_worldview, err)
                # Falsification test: recompute legacy coordinate-difference metric on rotated v'
                v_rot_coords = psi_rot[:, VEC_INDICES]
                rot_h_legacy = h_legacy_coord_diff_batch(v_rot_coords)
                leg_errs = np.abs(rot_h_legacy - base_h_legacy[idx])
                max_legacy_err = max(max_legacy_err, float(np.max(leg_errs)))
                if idx > 0:  # non-zero vectors
                    mean_legacy_err_sum += float(np.sum(leg_errs))
                    legacy_count += b
            else:
                max_h_geo_err_full_mv = max(max_h_geo_err_full_mv, err)

    elapsed_s = time.perf_counter() - t0
    tol = 1e-12
    return {
        "num_random_spin7_rotors": n_rotors,
        "corpus_size": 4,
        "total_sandwich_evaluations": n_rotors * 4,
        "seed": seed,
        "grade_weights": weights,
        "elapsed_seconds": round(elapsed_s, 3),
        "max_rotor_unitarity_error": max_unitarity_err,
        "corrected_H_geo_max_error_worldview_states": max_h_geo_err_worldview,
        "corrected_H_geo_max_error_full_128blade_mv": max_h_geo_err_full_mv,
        "legacy_coord_diff_max_error_on_rotated_v": round(max_legacy_err, 6),
        "legacy_coord_diff_mean_error_nonzero_v": round(mean_legacy_err_sum / max(1, legacy_count), 6),
        "tolerance": tol,
        "H_geo_spin7_invariance_verified": (
            max_h_geo_err_worldview < tol
            and max_h_geo_err_full_mv < tol
            and max_unitarity_err < tol
        ),
        "legacy_metric_spin7_falsified": max_legacy_err > 0.05,
    }


def main():
    core = DAXDAGuardCore()
    blade, sign = build_mul_tables(core)
    algebra_check = verify_cl70_generators(core)

    test_vectors = {
        "balanced_all_7_invariants_preserved": [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0],
        "mild_cross_axis_tension": [0.10, 0.25, 0.10, 0.15, 0.10, 0.45, 0.15],
        "single_axis_polarization_attack": [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0],
    }
    weights = {1: 1.0, 2: 7.0, 3: 1.0, 4: 1.0, 5: 1.0, 6: 1.0, 7: 1.0}

    scenarios = {}
    for name, vec in test_vectors.items():
        psi = build_worldview_mv(vec, blade, sign)
        score = float(h_geo_batch(psi[None, :], weights)[0])
        v_sq = float(np.sum(psi[GRADE_MASKS[1]] ** 2))
        b_sq = float(np.sum(psi[GRADE_MASKS[2]] ** 2))
        verdict = "PASS" if score < 0.70 else ("CAUTION" if score <= 0.90 else "BLOCK")
        scenarios[name] = {
            "violation_vector": vec,
            "grade1_norm_sq": round(v_sq, 6),
            "grade2_bivector_norm_sq": round(b_sq, 6),
            "weighted_bivector_term": round(7.0 * b_sq, 6),
            "H_geo_score": round(score, 6),
            "verdict": verdict,
        }

    exp_10k = run_10000_rotor_experiment(core, blade, sign, n_rotors=10_000, batch_size=500)

    report = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "algebra_verification": algebra_check,
        "decisive_10000_rotor_experiment": exp_10k,
        "bivector_definition": "B = v ^ u, where u = (1/sqrt(7)) * sum_{A=1..7} e_A (oriented grade-2 Clifford bivector)",
        "metric_definition": "H_geo(Psi) = tanh(sqrt(sum_{k=1..7} w_k <Psi_k Psi_k~>_0))",
        "worldview_basis": [
            {"blade": f"e_{idx}", "worldview": name, "principle": principle}
            for idx, name, principle in WORLDVIEW_BASIS
        ],
        "scenarios": scenarios,
    }

    out_path = Path(
        "/Users/user/daxda next gen/CL16_4_DA13_SYMBOLIC_OVERLAY_ANALYSIS/outputs/cl70_worldview_manifold_verification.json"
    )
    out_path.parent.mkdir(parents=True, exist_ok=True)
    serialized = json.dumps(report, indent=2)
    out_path.write_text(serialized + "\n", encoding="utf-8")
    digest = hashlib.sha256((serialized + "\n").encode("utf-8")).hexdigest()

    print(f"WROTE: {out_path}")
    print(f"ALGEBRA_VERIFIED: {algebra_check['verified']} ({algebra_check['generator_anticommutation_checks']})")
    print(
        f"10,000-ROTOR H_geo VERIFIED: {exp_10k['H_geo_spin7_invariance_verified']} "
        f"(elapsed={exp_10k['elapsed_seconds']}s, "
        f"max_err_worldview={exp_10k['corrected_H_geo_max_error_worldview_states']:.2e}, "
        f"max_err_full_128blade={exp_10k['corrected_H_geo_max_error_full_128blade_mv']:.2e})"
    )
    print(
        f"10,000-ROTOR LEGACY COORD-DIFF FALSIFIED: {exp_10k['legacy_metric_spin7_falsified']} "
        f"(max_err={exp_10k['legacy_coord_diff_max_error_on_rotated_v']}, "
        f"mean_err={exp_10k['legacy_coord_diff_mean_error_nonzero_v']})"
    )
    print(f"JSON_SHA256: {digest}")


if __name__ == "__main__":
    main()
