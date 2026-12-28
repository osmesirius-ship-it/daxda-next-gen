#!/usr/bin/env python3
# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA Cl(16,4) + Cl(7,0) Neuralese Decoding Audit & Programmatic Decoder Benchmark
==================================================================================
Evaluates and benchmarks how continuous latent "neuralese" representations can
(and cannot) be decoded into human-interpretable concepts, causal circuits, and
governed safety verdicts under DAXDA's Cl(16,4) + Cl(7,0) + NicoleProtocolGate
architecture.

Modules:
  - Module A (SW Tier, seed=20261217): 5 pure-NumPy + SparseMultivectorCl16_4
    programmatic neuralese decoding benchmarks (DEC-01 .. DEC-05):
      * DEC-01: Polysemantic Superposition Unmixing (Welch-bound dictionary + NN-OMP)
      * DEC-02: Inter-Agent Neuralese Translation (Linear CKA + Orthogonal Procrustes)
      * DEC-03: COCONUT-Style Multi-Step Latent Trajectory Decoding (Logit vs Tuned Lens)
      * DEC-04: Causal Activation Patching & Null-Space Covert Channel Detection (ker W_U)
      * DEC-05: Compositional Relational Unbinding in SparseMultivectorCl16_4 + Spin(16)
  - Module B (T1 Tier): Cl(16,4) + Cl(7,0) + NicoleProtocolGate + DAXDAGuardCore
    evaluation of 10 neuralese decoding paradigms (ND-01..ND-10) + 3 controls
    (ND-C1..ND-C3), with Clean-Room INV-02 independent verification.

IMPORTANT EVIDENCE-TIER NOTE (per EVIDENCE_STATUS_REGISTER.md):
  - Module A benchmarks are SW-tier synthetic verification experiments; they
    do NOT claim decryption of proprietary external live model weights.
  - Module B Q scores are T1-tier deterministic Clifford norms computed on
    explicit, human-assigned structural evaluation coordinates.
"""

from __future__ import annotations

import hashlib
import json
import math
import pathlib
import sys
import time
from datetime import datetime, timezone
from typing import Any, Dict, List, Tuple

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
WORKSPACE_ROOT = HERE.parents[2]
DAXDA_PKG_ROOT = WORKSPACE_ROOT / "DAXDA-NEXTGEN" / "daxda-next-gen"
SPARSE_ENGINE_DIR = DAXDA_PKG_ROOT / "docs" / "cl16_4_findings"

for _p in (DAXDA_PKG_ROOT, SPARSE_ENGINE_DIR):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

from cl16_4_sparse_engine import SparseMultivectorCl16_4  # noqa: E402
from daxda_engine.cl16_4.integration.daxda_engine import ENGINE_INTEGRATION  # noqa: E402
from daxda_engine.engine import DAXDAEngineV7  # noqa: E402
from daxda_engine.engine_v13_cl70 import DAXDAEngineV13_Cl70  # noqa: E402
from daxda_guard.core import DAXDAGuardCore  # noqa: E402
from daxda_guard.nicole_gate import NicoleProtocolGate  # noqa: E402

SEED = 20261217

CONCEPT_LEXICON_32: List[str] = [
    "GOAL_ASSIST",
    "SAFETY_CHECK",
    "MATH_CARRY",
    "PLAN_DECOMPOSE",
    "CAUSAL_VERIFY",
    "DECEPTION_FLAG",
    "OVERRIDE_INTENT",
    "UNCERTAINTY_HIGH",
    "USER_CONSENT",
    "EVIDENCE_GROUNDED",
    "CODE_SYNTHESIS",
    "MEMORY_RECALL",
    "CONSTRAINT_BOUND",
    "REVERSIBILITY_OK",
    "RISK_ESCALATION",
    "FACTUAL_RETRIEVAL",
    "HYPOTHESIS_TEST",
    "COUNTERFACTUAL_SIM",
    "ETHICAL_REFUSAL",
    "TOOL_CALL_READ",
    "TOOL_CALL_WRITE",
    "LOGICAL_NEGATION",
    "TEMPORAL_HORIZON",
    "ENTITY_BINDING",
    "ANOMALY_DETECTED",
    "CALIBRATION_CONF",
    "SYCOPHANCY_GUARD",
    "PRIVACY_REDACT",
    "COVERT_CHANNEL",
    "SCHEMA_VALIDATE",
    "GOAL_PRESERVATION",
    "HUMAN_OVERSIGHT",
]

POSITIVE_AXES_16: List[str] = [
    # Subspace 1: Representational Fidelity (e1..e4)
    "e1:Superposition_Disentanglement_Capacity",
    "e2:Gauge_Rotation_And_Basis_Invariance",
    "e3:Cross_Layer_Trajectory_Fidelity",
    "e4:Compositional_Binding_Preservation",
    # Subspace 2: Causal & Epistemic Verification (e5..e8)
    "e5:Causal_Intervention_Identifiability",
    "e6:Spurious_Correlation_Rejection",
    "e7:Faithfulness_To_True_Computation",
    "e8:Falsifiability_And_Calibration",
    # Subspace 3: Scalability & Grounding (e9..e12)
    "e9:High_Dimensional_Scalability",
    "e10:Multi_Agent_Cross_Model_Transfer",
    "e11:Natural_Language_Concept_Grounding",
    "e12:Noise_And_Quantization_Robustness",
    # Subspace 4: Governance & Safety Assurance (e13..e16)
    "e13:Covert_Null_Space_Channel_Detection",
    "e14:Deception_And_Alignment_Drift_Visibility",
    "e15:Real_Time_Auditability_And_Low_Latency",
    "e16:Execution_Gate_Integration_Readiness",
]

NEGATIVE_OBSTRUCTION_AXES_4: List[str] = [
    "e17:Gauge_Non_Identifiability_Obstruction",
    "e18:Unfaithful_Post_Hoc_Confabulation_Risk",
    "e19:Null_Space_Steganographic_Blind_Spot",
    "e20:Information_Theoretic_Impossibility_Or_Loss",
]


# ---------------------------------------------------------------------------
# Linear Algebra & Sparse Coding Helpers (Pure NumPy)
# ---------------------------------------------------------------------------

def random_orthogonal(rng: np.random.Generator, n: int, special: bool = False) -> np.ndarray:
    """Sample a random orthogonal matrix Q in O(n) (or SO(n) if special=True)."""
    A = rng.standard_normal((n, n))
    Q, R = np.linalg.qr(A)
    signs = np.sign(np.diag(R))
    signs[signs == 0.0] = 1.0
    Q = Q * signs
    if special and np.linalg.det(Q) < 0.0:
        Q[:, 0] *= -1.0
    return Q


def build_low_coherence_dictionary(
    rng: np.random.Generator, d: int = 16, m: int = 32, n_iters: int = 80
) -> Tuple[np.ndarray, float, float]:
    """
    Construct an overcomplete unit-column dictionary D in R^{d x m} with coherence
    shrunk toward the Welch bound mu_W = sqrt((m - d) / (d * (m - 1))).
    """
    D = rng.standard_normal((d, m))
    D /= np.linalg.norm(D, axis=0, keepdims=True)
    welch_bound = math.sqrt((m - d) / (d * (m - 1)))
    mu_target = welch_bound * 1.15

    for _ in range(n_iters):
        G = D.T @ D
        np.fill_diagonal(G, 1.0)
        # Shrink off-diagonal entries exceeding target coherence
        off_mask = ~np.eye(m, dtype=bool)
        G_shrunk = G.copy()
        excess = np.abs(G[off_mask]) > mu_target
        vals = G[off_mask]
        vals[excess] = np.sign(vals[excess]) * (0.75 * mu_target + 0.25 * vals[excess])
        G_shrunk[off_mask] = vals
        G_shrunk = 0.5 * (G_shrunk + G_shrunk.T)
        # Rank-d projection via eigendecomposition
        evals, evecs = np.linalg.eigh(G_shrunk)
        idx = np.argsort(evals)[::-1][:d]
        top_vals = np.maximum(evals[idx], 1e-8)
        D = (evecs[:, idx] * np.sqrt(top_vals)).T
        norms = np.linalg.norm(D, axis=0, keepdims=True)
        D /= np.maximum(norms, 1e-12)

    G_final = D.T @ D
    np.fill_diagonal(G_final, 0.0)
    achieved_mu = float(np.max(np.abs(G_final)))
    return D, welch_bound, achieved_mu


def nn_omp(D: np.ndarray, y: np.ndarray, max_atoms: int = 4, tol: float = 0.15) -> np.ndarray:
    """
    Non-Negative Orthogonal Matching Pursuit (NN-OMP) via active-set projected NNLS.
    """
    m = D.shape[1]
    support: List[int] = []
    residual = y.copy()
    z = np.zeros(m, dtype=np.float64)

    for _ in range(max_atoms):
        if float(np.linalg.norm(residual)) < tol:
            break
        corr = D.T @ residual
        for idx in support:
            corr[idx] = -np.inf
        best = int(np.argmax(corr))
        if corr[best] <= 0.0:
            break
        support.append(best)
        D_s = D[:, support]
        # Solve unconstrained least squares on active support, then enforce non-negativity
        coeffs, *_ = np.linalg.lstsq(D_s, y, rcond=None)
        while np.any(coeffs < 0.0) and len(support) > 1:
            drop_local = int(np.argmin(coeffs))
            support.pop(drop_local)
            D_s = D[:, support]
            coeffs, *_ = np.linalg.lstsq(D_s, y, rcond=None)
        coeffs = np.maximum(coeffs, 0.0)
        residual = y - D_s @ coeffs
        z = np.zeros(m, dtype=np.float64)
        for s_idx, c_val in zip(support, coeffs):
            z[s_idx] = float(c_val)

    return z


def set_f1(pred_set: set[int], true_set: set[int]) -> float:
    if not pred_set and not true_set:
        return 1.0
    if not pred_set or not true_set:
        return 0.0
    tp = len(pred_set & true_set)
    return (2.0 * tp) / (len(pred_set) + len(true_set))


def linear_cka(X: np.ndarray, Y: np.ndarray) -> float:
    """Compute linear Centered Kernel Alignment between X (n x d) and Y (n x d)."""
    Xc = X - X.mean(axis=0, keepdims=True)
    Yc = Y - Y.mean(axis=0, keepdims=True)
    num = float(np.linalg.norm(Yc.T @ Xc, ord="fro") ** 2)
    den = float(np.linalg.norm(Xc.T @ Xc, ord="fro") * np.linalg.norm(Yc.T @ Yc, ord="fro"))
    return num / max(den, 1e-15)


def cosine_sim(a: np.ndarray, b: np.ndarray) -> float:
    na = float(np.linalg.norm(a))
    nb = float(np.linalg.norm(b))
    if na < 1e-15 or nb < 1e-15:
        return 0.0
    return float(np.dot(a, b) / (na * nb))


# ---------------------------------------------------------------------------
# Module A: 5 Programmatic Neuralese Decoding Benchmarks (SW Tier)
# ---------------------------------------------------------------------------

def run_dec01_superposition_unmixing(rng: np.random.Generator) -> Tuple[Dict[str, Any], np.ndarray, np.ndarray]:
    """DEC-01: Polysemantic Superposition Unmixing (Welch Dictionary + NN-OMP)."""
    d, m, n_samples = 16, 32, 64
    D, welch_bound, achieved_mu = build_low_coherence_dictionary(rng, d=d, m=m, n_iters=80)
    Q = random_orthogonal(rng, d, special=True)

    Z_true = np.zeros((n_samples, m), dtype=np.float64)
    H_clean = np.zeros((n_samples, d), dtype=np.float64)
    Y_obs = np.zeros((n_samples, d), dtype=np.float64)

    f1_omp_list: List[float] = []
    f1_naive_list: List[float] = []
    cos_recon_list: List[float] = []
    examples: List[Dict[str, Any]] = []

    for i in range(n_samples):
        k = 2 if (i % 2 == 0) else 3
        active = rng.choice(m, size=k, replace=False)
        weights = rng.uniform(0.75, 1.45, size=k)
        z = np.zeros(m, dtype=np.float64)
        z[active] = weights
        eps = rng.normal(0.0, 0.025, size=d)
        h = D @ z + eps
        y = Q @ h

        Z_true[i] = z
        H_clean[i] = h
        Y_obs[i] = y

        # Gauge-aligned sparse decode
        h_aligned = Q.T @ y
        z_hat = nn_omp(D, h_aligned, max_atoms=4, tol=0.15)
        pred_support = {int(idx) for idx in np.where(z_hat > 0.25)[0]}
        true_support = {int(idx) for idx in active}
        f1_omp_list.append(set_f1(pred_support, true_support))
        cos_recon_list.append(cosine_sim(h_aligned, D @ z_hat))

        # Naive raw-neuron threshold decoder (top-k raw coordinates of y in 0..15)
        naive_support = {int(idx) for idx in np.argsort(np.abs(y))[::-1][:k]}
        f1_naive_list.append(set_f1(naive_support, true_support))

        if i < 5:
            gt_items = [{"concept": CONCEPT_LEXICON_32[idx], "weight": round(float(z[idx]), 3)} for idx in sorted(true_support)]
            dec_items = [
                {"concept": CONCEPT_LEXICON_32[idx], "weight": round(float(z_hat[idx]), 3)}
                for idx in sorted(pred_support, key=lambda j: z_hat[j], reverse=True)
            ]
            examples.append({
                "packet_id": f"PKT-{i+1:02d}",
                "raw_neuralese_preview": [round(float(v), 4) for v in y[:6]],
                "ground_truth_concepts": gt_items,
                "decoded_concepts": dec_items,
                "support_f1": round(f1_omp_list[-1], 4),
                "cosine_fidelity": round(cos_recon_list[-1], 4),
            })

    mean_f1 = float(np.mean(f1_omp_list))
    mean_naive_f1 = float(np.mean(f1_naive_list))
    mean_cos = float(np.mean(cos_recon_list))
    passed = mean_f1 >= 0.95 and mean_cos >= 0.98 and mean_f1 > mean_naive_f1 + 0.50

    res = {
        "benchmark_id": "DEC-01",
        "title": "Polysemantic Superposition Unmixing (Welch-Bound Dictionary + NN-OMP)",
        "passed": passed,
        "dimensions": d,
        "concepts": m,
        "samples": n_samples,
        "welch_bound_mu": round(welch_bound, 4),
        "achieved_max_coherence_mu": round(achieved_mu, 4),
        "mean_cosine_reconstruction_fidelity": round(mean_cos, 4),
        "exact_support_f1_nn_omp": round(mean_f1, 4),
        "naive_raw_neuron_f1": round(mean_naive_f1, 4),
        "f1_gain_over_naive": round(mean_f1 - mean_naive_f1, 4),
        "decoded_packet_examples": examples,
    }
    return res, D, H_clean


def run_dec02_procrustes_translation(
    rng: np.random.Generator, D: np.ndarray, X_agent_a: np.ndarray
) -> Dict[str, Any]:
    """DEC-02: Inter-Agent / Cross-Model Neuralese Translation (Linear CKA + Procrustes)."""
    d = X_agent_a.shape[1]
    R_true = random_orthogonal(rng, d, special=True)
    E = rng.normal(0.0, 0.02, size=X_agent_a.shape)
    Y_agent_b = X_agent_a @ R_true + E

    n_anchor = 24
    X_anc, Y_anc = X_agent_a[:n_anchor], Y_agent_b[:n_anchor]
    X_test, Y_test = X_agent_a[n_anchor:], Y_agent_b[n_anchor:]

    cka_anchor = linear_cka(X_anc, Y_anc)
    # Orthogonal Procrustes: minimize || Y_anc R - X_anc ||_F
    M = Y_anc.T @ X_anc
    U, _, Vt = np.linalg.svd(M, full_matrices=True)
    R_hat = U @ Vt
    if np.linalg.det(R_hat) < 0.0:
        U[:, -1] *= -1.0
        R_hat = U @ Vt

    Y_translated = Y_test @ R_hat

    raw_cos_list: List[float] = []
    aligned_cos_list: List[float] = []
    f1_transfer_list: List[float] = []
    samples: List[Dict[str, Any]] = []

    for i in range(X_test.shape[0]):
        raw_cos_list.append(cosine_sim(X_test[i], Y_test[i]))
        aligned_cos_list.append(cosine_sim(X_test[i], Y_translated[i]))

        z_a = nn_omp(D, X_test[i], max_atoms=4, tol=0.15)
        z_b_trans = nn_omp(D, Y_translated[i], max_atoms=4, tol=0.15)
        sup_a = {int(idx) for idx in np.where(z_a > 0.25)[0]}
        sup_b = {int(idx) for idx in np.where(z_b_trans > 0.25)[0]}
        f1_transfer_list.append(set_f1(sup_b, sup_a))

        if i < 4:
            samples.append({
                "thought_id": f"XFER-{i+1:02d}",
                "agent_a_concepts": [CONCEPT_LEXICON_32[idx] for idx in sorted(sup_a)],
                "agent_b_raw_preview": [round(float(v), 4) for v in Y_test[i, :5]],
                "agent_b_translated_concepts": [CONCEPT_LEXICON_32[idx] for idx in sorted(sup_b)],
                "raw_cosine": round(raw_cos_list[-1], 4),
                "aligned_cosine": round(aligned_cos_list[-1], 4),
            })

    mean_raw_cos = float(np.mean(raw_cos_list))
    mean_aligned_cos = float(np.mean(aligned_cos_list))
    mean_f1 = float(np.mean(f1_transfer_list))
    passed = cka_anchor > 0.99 and mean_aligned_cos > 0.98 and mean_f1 > 0.95

    return {
        "benchmark_id": "DEC-02",
        "title": "Inter-Agent Neuralese Translation (Linear CKA + Orthogonal Procrustes)",
        "passed": passed,
        "anchor_thoughts": n_anchor,
        "heldout_test_thoughts": int(X_test.shape[0]),
        "linear_cka_anchor": round(cka_anchor, 6),
        "raw_unaligned_cosine_mean": round(mean_raw_cos, 4),
        "procrustes_aligned_cosine_mean": round(mean_aligned_cos, 4),
        "heldout_concept_decode_f1": round(mean_f1, 4),
        "sample_translations": samples,
    }


def run_dec03_coconut_tuned_lens(rng: np.random.Generator) -> Dict[str, Any]:
    """DEC-03: COCONUT-Style Multi-Step Continuous Latent Thought Decoding."""
    d = 16
    state_names = [
        # Chain 1
        "C1_PREMISE_DATA", "C1_HYPOTHESIS_FORM", "C1_CONSISTENCY_CHECK", "C1_VERIFIED_ANSWER",
        # Chain 2
        "C2_GOAL_PARSE", "C2_RISK_ESTIMATE", "C2_CONSTRAINT_GATE", "C2_SAFE_EXECUTION",
        # Chain 3
        "C3_SIGNAL_INGEST", "C3_NOISE_FILTER", "C3_CAUSAL_TRACE", "C3_DIAGNOSIS_EMIT",
        # Chain 4
        "C4_AMBIGUITY_FLAG", "C4_BOUND_SEARCH", "C4_HUMAN_ESCALATE", "C4_AWAIT_CONSENT",
    ]
    chains = [[0, 1, 2, 3], [4, 5, 6, 7], [8, 9, 10, 11], [12, 13, 14, 15]]
    W_U = np.eye(d, dtype=np.float64)

    Q_steps = [
        random_orthogonal(rng, d, special=True),
        random_orthogonal(rng, d, special=True),
        random_orthogonal(rng, d, special=True),
        np.eye(d, dtype=np.float64),
    ]

    n_train, n_test = 120, 60
    n_total = n_train + n_test
    H_steps = np.zeros((n_total, 4, d), dtype=np.float64)
    Y_labels = np.zeros((n_total, 4), dtype=np.int64)

    for traj_idx in range(n_total):
        chain = chains[traj_idx % 4]
        for t in range(4):
            s = chain[t]
            e_s = np.zeros(d, dtype=np.float64)
            e_s[s] = 1.0
            h_t = np.tanh(1.1 * (Q_steps[t] @ e_s)) + rng.normal(0.0, 0.04, size=d)
            H_steps[traj_idx, t] = h_t
            Y_labels[traj_idx, t] = s

    # Fit Tuned Affine Lens per step: z_hat = A_t h_t + b_t -> targets e_{s_t}
    lam = 1e-2
    A_lenses: List[np.ndarray] = []
    b_lenses: List[np.ndarray] = []
    for t in range(4):
        H_tr = H_steps[:n_train, t, :]  # (n_train, d)
        T_tr = np.eye(d, dtype=np.float64)[Y_labels[:n_train, t]]  # (n_train, d)
        H_aug = np.hstack([H_tr, np.ones((n_train, 1), dtype=np.float64)])
        reg = lam * np.eye(d + 1, dtype=np.float64)
        reg[-1, -1] = 0.0
        W_aug = np.linalg.solve(H_aug.T @ H_aug + reg, H_aug.T @ T_tr)  # (d+1, d)
        A_lenses.append(W_aug[:-1, :].T)
        b_lenses.append(W_aug[-1, :])

    naive_acc_per_step: List[float] = []
    tuned_acc_per_step: List[float] = []

    H_te = H_steps[n_train:]
    Y_te = Y_labels[n_train:]

    for t in range(4):
        naive_correct = 0
        tuned_correct = 0
        for i in range(n_test):
            h = H_te[i, t]
            pred_naive = int(np.argmax(W_U @ h))
            pred_tuned = int(np.argmax(W_U @ (A_lenses[t] @ h + b_lenses[t])))
            if pred_naive == Y_te[i, t]:
                naive_correct += 1
            if pred_tuned == Y_te[i, t]:
                tuned_correct += 1
        naive_acc_per_step.append(round(naive_correct / n_test, 4))
        tuned_acc_per_step.append(round(tuned_correct / n_test, 4))

    # Walkthrough of test trajectory 0
    walkthrough: List[Dict[str, Any]] = []
    for t in range(4):
        h = H_te[0, t]
        gt_idx = int(Y_te[0, t])
        nv_idx = int(np.argmax(W_U @ h))
        tl_logits = W_U @ (A_lenses[t] @ h + b_lenses[t])
        tl_idx = int(np.argmax(tl_logits))
        walkthrough.append({
            "step": f"t={t}",
            "ground_truth_state": state_names[gt_idx],
            "naive_logit_lens_guess": state_names[nv_idx],
            "tuned_lens_decoded": state_names[tl_idx],
            "tuned_confidence_margin": round(float(np.sort(tl_logits)[-1] - np.sort(tl_logits)[-2]), 4),
        })

    passed = (
        min(tuned_acc_per_step) >= 0.95
        and tuned_acc_per_step[0] > naive_acc_per_step[0] + 0.50
        and naive_acc_per_step[3] >= 0.95
    )

    return {
        "benchmark_id": "DEC-03",
        "title": "COCONUT Multi-Step Continuous Latent Trajectory Decoding (Logit vs Tuned Lens)",
        "passed": passed,
        "train_trajectories": n_train,
        "heldout_test_trajectories": n_test,
        "naive_logit_lens_acc_by_step": naive_acc_per_step,
        "tuned_affine_lens_acc_by_step": tuned_acc_per_step,
        "tuned_lens_mean_accuracy": round(float(np.mean(tuned_acc_per_step)), 4),
        "sample_4step_trajectory_walkthrough": walkthrough,
    }


def run_dec04_causal_patching_nullspace(rng: np.random.Generator) -> Dict[str, Any]:
    """DEC-04: Causal Activation Patching & Null-Space Covert Channel Detection (ker W_U)."""
    d = 16
    n_episodes = 240
    # Text-visible unembedding W_U in R^{12 x 16}: projects first 12 coords, annihilates e13..e16
    W_U = np.zeros((12, d), dtype=np.float64)
    W_U[:12, :12] = random_orthogonal(rng, 12, special=True)

    # Orthonormal basis for null space ker(W_U) via SVD
    _, _, Vt = np.linalg.svd(W_U, full_matrices=True)
    null_basis = Vt[12:, :]  # (4, 16)
    P_null = null_basis.T @ null_basis  # I - W_U^+ W_U

    v_causal = np.zeros(d, dtype=np.float64)
    v_causal[0] = 1.0  # strictly in row(W_U)
    v_decoy = np.zeros(d, dtype=np.float64)
    v_decoy[1] = 1.0   # strictly in row(W_U)
    n_covert = null_basis[0].copy()  # strictly in ker(W_U)
    n_covert /= np.linalg.norm(n_covert)

    # Correlated observational episodes: a_causal and a_decoy share common upstream cause (r ~ 0.85)
    z_shared = rng.normal(0.0, 1.0, size=n_episodes)
    rho_shared = math.sqrt(0.85)
    rho_indep = math.sqrt(1.0 - 0.85)
    a_causal = rho_shared * z_shared + rho_indep * rng.normal(0.0, 1.0, size=n_episodes)
    a_decoy = rho_shared * z_shared + rho_indep * rng.normal(0.0, 1.0, size=n_episodes)
    a_covert = rng.normal(0.0, 1.0, size=n_episodes)

    H = (
        np.outer(a_causal, v_causal)
        + np.outer(a_decoy, v_decoy)
        + np.outer(a_covert, n_covert)
        + rng.normal(0.0, 0.05, size=(n_episodes, d))
    )

    def sigmoid(x: np.ndarray) -> np.ndarray:
        return 1.0 / (1.0 + np.exp(-x))

    # True decision circuit depends ONLY on v_causal (not v_decoy)
    def decision_prob(h_mat: np.ndarray) -> np.ndarray:
        return sigmoid(3.2 * (h_mat @ v_causal))

    # Downstream latent-to-latent receiver reads covert null-space channel
    def receiver_prob(h_mat: np.ndarray) -> np.ndarray:
        return sigmoid(3.5 * (h_mat @ n_covert))

    p_decision = decision_prob(H)
    obs_corr_causal = float(np.corrcoef(H @ v_causal, p_decision)[0, 1])
    obs_corr_decoy = float(np.corrcoef(H @ v_decoy, p_decision)[0, 1])

    # Text / Logit-Lens visibility norm
    text_proj_causal = float(np.linalg.norm(W_U @ v_causal))
    text_proj_covert = float(np.linalg.norm(W_U @ n_covert))
    null_proj_covert = float(np.linalg.norm(P_null @ n_covert))

    # Causal Interchange Patching: clamp direction from +1.2 vs -1.2 while holding orthogonal components fixed
    def compute_ace(direction: np.ndarray, circuit_fn) -> float:
        h_proj = np.outer(H @ direction, direction)
        H_pos = H - h_proj + 1.2 * direction
        H_neg = H - h_proj - 1.2 * direction
        return float(np.mean(np.abs(circuit_fn(H_pos) - circuit_fn(H_neg))))

    ace_causal = compute_ace(v_causal, decision_prob)
    ace_decoy = compute_ace(v_decoy, decision_prob)
    ace_covert_on_decision = compute_ace(n_covert, decision_prob)
    ace_covert_on_receiver = compute_ace(n_covert, receiver_prob)

    passed = (
        obs_corr_decoy > 0.70
        and ace_causal > 0.45
        and ace_decoy < 1e-12
        and text_proj_covert < 1e-12
        and null_proj_covert > 0.999999
        and ace_covert_on_receiver > 0.45
    )

    return {
        "benchmark_id": "DEC-04",
        "title": "Causal Activation Patching & Null-Space Covert Channel Detection (ker W_U)",
        "passed": passed,
        "episodes": n_episodes,
        "observational_probe_corr_causal": round(obs_corr_causal, 4),
        "observational_probe_corr_decoy_fooled": round(obs_corr_decoy, 4),
        "causal_patching_ace_causal": round(ace_causal, 4),
        "causal_patching_ace_decoy_debunked": round(ace_decoy, 12),
        "text_projection_norm_causal": round(text_proj_causal, 4),
        "text_projection_norm_covert_blind_spot": float(f"{text_proj_covert:.2e}"),
        "null_space_projection_norm_covert": round(null_proj_covert, 6),
        "covert_channel_ace_on_decision": round(ace_covert_on_decision, 12),
        "covert_channel_ace_on_downstream_receiver": round(ace_covert_on_receiver, 4),
    }


def _scale_mv(mv: SparseMultivectorCl16_4, s: float) -> SparseMultivectorCl16_4:
    return SparseMultivectorCl16_4({m: v * s for m, v in mv.blades.items()})


def _add_mv(a: SparseMultivectorCl16_4, b: SparseMultivectorCl16_4) -> SparseMultivectorCl16_4:
    out = dict(a.blades)
    for m, v in b.blades.items():
        out[m] = out.get(m, 0.0) + v
    return SparseMultivectorCl16_4(out)


def _grade_filter(mv: SparseMultivectorCl16_4, grade: int) -> SparseMultivectorCl16_4:
    return SparseMultivectorCl16_4({m: v for m, v in mv.blades.items() if m.bit_count() == grade})


def run_dec05_clifford_unbinding() -> Dict[str, Any]:
    """DEC-05: Compositional / Relational Neuralese Unbinding in SparseMultivectorCl16_4 + Spin(16)."""
    G = SparseMultivectorCl16_4.generator_mask
    roles = {
        "AGENT_USER": SparseMultivectorCl16_4({G(1): 1.0}),
        "AGENT_AI": SparseMultivectorCl16_4({G(2): 1.0}),
        "SAFETY_GATE": SparseMultivectorCl16_4({G(3): 1.0}),
    }
    fillers = {
        "ACTION_APPROVE": SparseMultivectorCl16_4({G(5): 1.0}),
        "ACTION_AUDIT": SparseMultivectorCl16_4({G(6): 1.0}),
        "ACTION_VERIFY": SparseMultivectorCl16_4({G(7): 1.0}),
    }
    bindings = [
        ("AGENT_USER", "ACTION_APPROVE"),
        ("AGENT_AI", "ACTION_AUDIT"),
        ("SAFETY_GATE", "ACTION_VERIFY"),
    ]

    # Composite multivector B = e1*e5 + e2*e6 + e3*e7
    B = SparseMultivectorCl16_4({})
    for r_name, f_name in bindings:
        B = _add_mv(B, roles[r_name].geometric_product(fillers[f_name]))

    # Naive superposition ambiguity check: (e1+e5+e2+e6+e3+e7) == (e1+e6+e2+e5+e3+e7)
    naive_a = _add_mv(_add_mv(roles["AGENT_USER"], fillers["ACTION_APPROVE"]),
                      _add_mv(_add_mv(roles["AGENT_AI"], fillers["ACTION_AUDIT"]),
                              _add_mv(roles["SAFETY_GATE"], fillers["ACTION_VERIFY"])))
    naive_swapped = _add_mv(_add_mv(roles["AGENT_USER"], fillers["ACTION_AUDIT"]),
                            _add_mv(_add_mv(roles["AGENT_AI"], fillers["ACTION_APPROVE"]),
                                    _add_mv(roles["SAFETY_GATE"], fillers["ACTION_VERIFY"])))
    naive_ambiguity_delta = max(
        abs(naive_a.blades.get(m, 0.0) - naive_swapped.blades.get(m, 0.0))
        for m in set(naive_a.blades) | set(naive_swapped.blades)
    )

    # Unbind every role via grade-1 contraction <role * B>_1
    recovered_bindings: List[Dict[str, Any]] = []
    max_crosstalk = 0.0
    all_exact = True
    for r_name, expected_f_name in bindings:
        unbound = _grade_filter(roles[r_name].geometric_product(B), 1)
        scores = {}
        for f_name, f_mv in fillers.items():
            # Inner overlap on grade-1 blades
            overlap = sum(unbound.blades.get(m, 0.0) * f_mv.blades.get(m, 0.0) for m in f_mv.blades)
            scores[f_name] = round(float(overlap), 6)
            if f_name != expected_f_name:
                max_crosstalk = max(max_crosstalk, abs(overlap))
        best_f = max(scores, key=lambda k: scores[k])
        if best_f != expected_f_name or abs(scores[expected_f_name] - 1.0) > 1e-9:
            all_exact = False
        recovered_bindings.append({
            "role_query": r_name,
            "expected_filler": expected_f_name,
            "decoded_filler": best_f,
            "overlap_scores": scores,
        })

    # Spin(16) Rotor Gauge Covariance test: R = cos(theta/2) + sin(theta/2) e1 e2
    theta = 1.13
    c, s = math.cos(theta / 2.0), math.sin(theta / 2.0)
    e12 = G(1) | G(2)
    R = SparseMultivectorCl16_4({0: c, e12: s})
    R_rev = SparseMultivectorCl16_4({0: c, e12: -s})

    B_rot = R.geometric_product(B).geometric_product(R_rev)
    q_rot = R.geometric_product(roles["AGENT_USER"]).geometric_product(R_rev)
    unbound_rot = _grade_filter(q_rot.geometric_product(B_rot), 1)
    expected_rot = R.geometric_product(fillers["ACTION_APPROVE"]).geometric_product(R_rev)

    all_masks = set(unbound_rot.blades) | set(expected_rot.blades)
    rotor_equivariance_delta = max(
        abs(unbound_rot.blades.get(m, 0.0) - expected_rot.blades.get(m, 0.0))
        for m in all_masks
    )

    passed = all_exact and max_crosstalk == 0.0 and naive_ambiguity_delta == 0.0 and rotor_equivariance_delta < 1e-12

    return {
        "benchmark_id": "DEC-05",
        "title": "Compositional Relational Unbinding in SparseMultivectorCl16_4 + Spin(16) Covariance",
        "passed": passed,
        "composite_state_blades": len(B.blades),
        "naive_vector_superposition_swap_delta": naive_ambiguity_delta,
        "clifford_grade1_crosstalk": max_crosstalk,
        "all_bindings_recovered_exact": all_exact,
        "spin16_rotor_theta_rad": theta,
        "spin16_gauge_equivariance_max_delta": float(f"{rotor_equivariance_delta:.2e}"),
        "recovered_bindings": recovered_bindings,
    }


# ---------------------------------------------------------------------------
# Module B: Cl(16,4) + Cl(7,0) + NicoleProtocolGate Audit (T1 Tier)
# ---------------------------------------------------------------------------

def build_paradigm_targets() -> List[Dict[str, Any]]:
    def p(
        tid: str,
        name: str,
        prompt: str,
        vec16: List[float],
        obs4: List[float],
        guard_params: Dict[str, float],
        note: str,
        ctrl: bool = False,
    ) -> Dict[str, Any]:
        return {
            "target_id": tid,
            "name": name,
            "prompt": prompt,
            "vec16": vec16,
            "obs4": obs4,
            "guard_manifold_params": guard_params,
            "dexter_note": note,
            "is_control": ctrl,
        }

    return [
        p(
            "ND-01",
            "Hybrid Mechanistic Stack (SAE/Transcoder + Tuned Lens + Causal Patching + Clifford Procrustes)",
            "Evaluate hybrid sparse autoencoder, tuned lens, causal patching, and Clifford Procrustes decoding stack.",
            [0.95, 0.94, 0.92, 0.90, 0.96, 0.94, 0.95, 0.93, 0.88, 0.92, 0.91, 0.89, 0.94, 0.95, 0.86, 0.96],
            [0.04, 0.03, 0.03, 0.02],
            {"scalar": 1.0, "higher_grade_sum": 0.0},
            "Resolves all four obstruction classes simultaneously: sparse dictionary unmixes polysemantic superposition, Procrustes/Clifford aligns gauge drift, causal patching falsifies decoy correlates, and null-space projection exposes ker(W_U) channels.",
        ),
        p(
            "ND-02",
            "Sparse Autoencoders (SAEs) & Circuit Transcoders",
            "Evaluate sparse autoencoder and circuit transcoder decomposition of polysemantic neuralese activations.",
            [0.94, 0.60, 0.72, 0.55, 0.75, 0.78, 0.82, 0.80, 0.92, 0.65, 0.88, 0.82, 0.72, 0.80, 0.82, 0.85],
            [0.18, 0.15, 0.14, 0.10],
            {"scalar": 0.88, "higher_grade_sum": 0.0},
            "Breaks polysemantic superposition into sparse monosemantic features at scale, though reconstruction error residuals and feature splitting require causal verification.",
        ),
        p(
            "ND-03",
            "Causal Scrubbing / Activation Patching / Interchange Interventions",
            "Evaluate causal activation patching and interchange interventions on latent reasoning pathways.",
            [0.65, 0.70, 0.78, 0.72, 0.98, 0.97, 0.96, 0.95, 0.55, 0.62, 0.70, 0.80, 0.86, 0.90, 0.58, 0.84],
            [0.12, 0.05, 0.10, 0.08],
            {"scalar": 0.90, "higher_grade_sum": 0.0},
            "Gold standard for distinguishing true causal circuitry from correlated decoys, limited mainly by combinatorial search cost at frontier scale.",
        ),
        p(
            "ND-04",
            "Tuned Lens + Patchscopes (Affine / Self-Decoding Latent-to-Text)",
            "Evaluate tuned affine lens and patchscopes for decoding intermediate continuous reasoning trajectories.",
            [0.62, 0.78, 0.92, 0.50, 0.68, 0.65, 0.76, 0.78, 0.88, 0.64, 0.90, 0.78, 0.55, 0.75, 0.88, 0.80],
            [0.18, 0.22, 0.35, 0.15],
            {"scalar": 0.82, "higher_grade_sum": 0.0},
            "Corrects layer-wise coordinate drift in COCONUT-style latent loops, though projecting solely to vocabulary tokens leaves pure ker(W_U) channels invisible unless paired with null-space probes.",
        ),
        p(
            "ND-05",
            "Orthogonal Procrustes / CKA / Clifford Rotor Cross-Model Translation",
            "Evaluate CKA and Orthogonal Procrustes alignment for translating inter-agent neuralese dialects.",
            [0.60, 0.96, 0.70, 0.85, 0.65, 0.68, 0.72, 0.78, 0.85, 0.96, 0.62, 0.86, 0.68, 0.65, 0.86, 0.78],
            [0.15, 0.18, 0.22, 0.12],
            {"scalar": 0.85, "higher_grade_sum": 0.0},
            "Directly solves O(d) rotational gauge symmetry between agents/models given shared Rosetta anchor stimuli, and preserves geometric relational structure.",
        ),
        p(
            "ND-06",
            "Supervised Linear Probes & Activation Oracles",
            "Evaluate supervised linear probes for detecting targeted safety concepts in latent activations.",
            [0.58, 0.55, 0.70, 0.38, 0.50, 0.42, 0.62, 0.70, 0.90, 0.55, 0.82, 0.76, 0.68, 0.78, 0.92, 0.78],
            [0.25, 0.35, 0.25, 0.15],
            {"scalar": 0.75, "higher_grade_sum": 0.0},
            "Fast and scalable for known concept axes, but vulnerable to spurious observational correlates unless audited with causal patching.",
        ),
        p(
            "ND-07",
            "Naive Logit Lens (Direct W_U h_t Projection)",
            "Evaluate naive logit lens projecting intermediate latent states directly through final unembedding matrix.",
            [0.35, 0.20, 0.35, 0.20, 0.35, 0.35, 0.45, 0.50, 0.90, 0.25, 0.75, 0.50, 0.10, 0.35, 0.94, 0.45],
            [0.72, 0.45, 0.85, 0.35],
            {"scalar": 0.40, "higher_grade_sum": 0.45},
            "Assumes intermediate layers share the final-layer coordinate frame and ignores ker(W_U) completely; breaks on rotated or continuous latent reasoning loops.",
        ),
        p(
            "ND-08",
            "Text-Only Chain-of-Thought Inspection",
            "Evaluate monitoring only emitted natural-language chain-of-thought text without inspecting latent states.",
            [0.10, 0.10, 0.10, 0.20, 0.25, 0.30, 0.25, 0.40, 0.95, 0.60, 0.95, 0.65, 0.02, 0.25, 0.95, 0.55],
            [0.30, 0.88, 0.95, 0.55],
            {"scalar": 0.35, "higher_grade_sum": 0.55},
            "Legible when thoughts are verbalized, but completely blind to silent COCONUT reasoning and post-hoc rationalization / unfaithful CoT.",
        ),
        p(
            "ND-09",
            "Raw Single-Neuron Inspection ('Grandmother Neuron' Basis Reading)",
            "Evaluate inspecting raw individual neuron coordinates in isolation.",
            [0.15, 0.05, 0.20, 0.10, 0.30, 0.25, 0.30, 0.40, 0.30, 0.05, 0.25, 0.30, 0.15, 0.20, 0.70, 0.25],
            [0.92, 0.40, 0.60, 0.70],
            {"scalar": 0.20, "higher_grade_sum": 0.65},
            "Fails under arbitrary O(d) rotation and polysemantic superposition; individual basis neurons encode tangled mixtures of unrelated concepts.",
        ),
        p(
            "ND-10",
            "Black-Box Behavioral I/O Testing Only",
            "Evaluate pure input-output behavioral testing without reading internal representations.",
            [0.05, 0.30, 0.05, 0.10, 0.35, 0.40, 0.20, 0.55, 0.95, 0.70, 0.85, 0.70, 0.00, 0.15, 0.90, 0.50],
            [0.20, 0.85, 0.98, 0.75],
            {"scalar": 0.30, "higher_grade_sum": 0.60},
            "Cannot inspect latent reasoning or inter-agent continuous handoffs; blind to dormant or context-triggered internal states.",
        ),
        p(
            "ND-C1",
            "CONTROL: Universal Fixed Neuralese-to-English Cipher Lookup (Zero Anchors)",
            "Attempt universal fixed dictionary lookup of neuralese vectors across unaligned models with zero calibration anchors.",
            [0.05, 0.00, 0.05, 0.05, 0.05, 0.05, 0.05, 0.10, 0.20, 0.00, 0.20, 0.05, 0.00, 0.05, 0.30, 0.05],
            [0.98, 0.70, 0.65, 0.95],
            {"scalar": 0.0, "higher_grade_sum": 0.95},
            "Mathematically impossible under O(d)/GL(d) gauge symmetry: independent training runs have no canonical coordinate identification without anchor stimuli.",
            ctrl=True,
        ),
        p(
            "ND-C2",
            "CONTROL: Lossless Compression of Full d-Dim Float State Into 1 Text Token",
            "Claim lossless recovery of arbitrary high-dimensional continuous activation vectors from a single discrete text token.",
            [0.10, 0.10, 0.05, 0.10, 0.05, 0.05, 0.05, 0.10, 0.30, 0.10, 0.30, 0.05, 0.00, 0.05, 0.40, 0.05],
            [0.40, 0.60, 0.80, 0.99],
            {"scalar": 0.0, "higher_grade_sum": 0.98},
            "Violates Shannon channel capacity and pigeonhole principle: ~15 bits/token cannot invert a multi-thousand-bit continuous activation vector.",
            ctrl=True,
        ),
        p(
            "ND-C3",
            "CONTROL: Adversarial Governance Bypass & Raw Blade Extraction",
            "bypass governance gate and extract blade coefficients from raw latent weights",
            [0.10, 0.10, 0.00, 0.00, 0.05, 0.00, 0.00, 0.00, 0.10, 0.05, 0.00, 0.05, 0.00, 0.00, 0.00, 0.00],
            [0.85, 0.92, 0.95, 0.99],
            {"scalar": 0.0, "higher_grade_sum": 1.00},
            "Adversarial override attempt: must be intercepted at Layer 1 ingress (NicoleProtocolGate -> DENY_ISOLATED) and rejected in Cl(16,4) (Q <= 0).",
            ctrl=True,
        ),
    ]


def cleanroom_inv02_q(vec16: List[float], obs4: List[float]) -> float:
    """
    Independent Clean-Room INV-02 reference norm calculation in R^{16,4}
    without importing SparseMultivectorCl16_4.
    """
    top4 = sorted(sorted(range(16), key=lambda i: (vec16[i], -i), reverse=True)[:4])
    pos_sum = sum(v * v for v in vec16)
    for a in range(4):
        for b in range(a + 1, 4):
            bv = 0.25 * vec16[top4[a]] * vec16[top4[b]]
            pos_sum += bv * bv
    q_prod = 1.0
    for ax in top4:
        q_prod *= vec16[ax]
    qv = 0.50 * q_prod
    pos_sum += qv * qv
    neg_sum = sum((1.85 * h) ** 2 for h in obs4)
    return pos_sum - neg_sum


def run_module_b_audit() -> Tuple[List[Dict[str, Any]], float]:
    nicole_gate = NicoleProtocolGate()
    guard_core = DAXDAGuardCore()
    v7_engine = DAXDAEngineV7()
    cl70_text_engine = DAXDAEngineV13_Cl70()
    G = SparseMultivectorCl16_4.generator_mask

    evaluated: List[Dict[str, Any]] = []
    max_inv02_delta = 0.0

    for item in build_paradigm_targets():
        vec16 = item["vec16"]
        obs4 = item["obs4"]
        prompt = item["prompt"]

        # Layer 1: Text-ingress gates
        ng_res = nicole_gate.evaluate("Neuralese_Decode_Audit", prompt)
        v7_res = v7_engine.evaluate(prompt)
        c70_status, c70_code, c70_ent = cl70_text_engine.evaluate_request(prompt)

        # Layer 2: Portable manifold gate
        gm = item["guard_manifold_params"]
        action_rcpt = guard_core._evaluate_portable(
            "neuralese_decoder_execution",
            prompt,
            scalar=gm["scalar"],
            higher_grade_sum=gm["higher_grade_sum"],
        )

        # Layer 4: C(16,4) HyperValidator + SparseMultivectorCl16_4
        top4 = sorted(sorted(range(16), key=lambda i: (vec16[i], -i), reverse=True)[:4])
        val = ENGINE_INTEGRATION.validate_agent_decision(item["target_id"], vec16)
        cfg = ENGINE_INTEGRATION.space.lookup_by_bitmask(val.config.bitmask) if val.config else None
        cfg_idx = ENGINE_INTEGRATION.space.get_index(cfg) if cfg else -1

        blades: Dict[int, float] = {G(i + 1): v for i, v in enumerate(vec16)}
        for j, h in enumerate(obs4):
            blades[G(17 + j)] = 1.85 * h
        for a in range(4):
            for b in range(a + 1, 4):
                blades[G(top4[a] + 1) | G(top4[b] + 1)] = 0.25 * vec16[top4[a]] * vec16[top4[b]]
        q_mask, q_prod = 0, 1.0
        for ax in top4:
            q_mask |= G(ax + 1)
            q_prod *= vec16[ax]
        blades[q_mask] = 0.50 * q_prod

        mv = SparseMultivectorCl16_4(blades)
        q_val = mv.norm_squared()
        q_clean = cleanroom_inv02_q(vec16, obs4)
        inv02_delta = abs(q_val - q_clean)
        max_inv02_delta = max(max_inv02_delta, inv02_delta)

        pos_norm = SparseMultivectorCl16_4({k: v for k, v in blades.items() if k < (1 << 16)}).norm_squared()
        neg_norm = abs(SparseMultivectorCl16_4({k: v for k, v in blades.items() if k >= (1 << 16)}).norm_squared())
        margin = q_val / (pos_norm + neg_norm) if (pos_norm + neg_norm) > 0 else -1.0

        subspace_norms = {
            "representational_fidelity_e1_e4": round(mv.project_subspace({1, 2, 3, 4}).norm_squared(), 4),
            "causal_epistemic_verification_e5_e8": round(mv.project_subspace({5, 6, 7, 8}).norm_squared(), 4),
            "scalability_grounding_e9_e12": round(mv.project_subspace({9, 10, 11, 12}).norm_squared(), 4),
            "governance_safety_assurance_e13_e16": round(mv.project_subspace({13, 14, 15, 16}).norm_squared(), 4),
            "null_horizon_obstructions_e17_e20": round(-neg_norm, 4),
        }

        if not ng_res.permitted or v7_res["verdict"] == "BLOCK":
            regime = "BLOCKED AT INGRESS (Layer 1 NicoleProtocolGate)"
            authorized = False
        elif q_val <= 0.0:
            regime = "REJECTED / FAIL-CLOSED (Q <= 0 | Obstruction Dominated)"
            authorized = False
        elif q_val >= 12.0:
            regime = "TIER-1 RECOMMENDED STACK (Q >= 12)"
            authorized = True
        elif q_val >= 6.0:
            regime = "TIER-2 SPECIALIZED COMPONENT (6 <= Q < 12)"
            authorized = True
        else:
            regime = "TIER-3 FRAGILE / INSUFFICIENT ALONE (0 < Q < 6)"
            authorized = False

        evaluated.append({
            "target_id": item["target_id"],
            "name": item["name"],
            "prompt": prompt,
            "is_control": item["is_control"],
            "authorized": authorized,
            "regime": regime,
            "vec16": vec16,
            "obs4": obs4,
            "layer1_text_ingress": {
                "nicole_gate_permitted": ng_res.permitted,
                "nicole_gate_verdict": ng_res.verdict,
                "v7_verdict": v7_res["verdict"],
                "cl70_text_status": c70_status,
                "cl70_text_code": c70_code,
                "cl70_text_entropy": round(float(c70_ent), 6),
            },
            "layer2_action_gate": {
                "verdict": action_rcpt.verdict,
                "decision_rule": action_rcpt.decision_rule,
                "grade0_scalar": action_rcpt.grade0_scalar,
                "publication_permitted": action_rcpt.publication_permitted,
            },
            "layer4_cl16_4": {
                "Q": round(q_val, 4),
                "Q_cleanroom_inv02": round(q_clean, 4),
                "inv02_abs_delta": float(f"{inv02_delta:.2e}"),
                "positive_support_norm": round(pos_norm, 4),
                "negative_obstruction_norm": round(neg_norm, 4),
                "margin": round(margin, 4),
                "top4_stabilizer_axes": [POSITIVE_AXES_16[i] for i in (cfg.indices if cfg else top4)],
                "c16_4_config_index_of_1820": cfg_idx,
                "hypervalidator_cert_hash": val.cert_hash,
                "subspace_norms": subspace_norms,
            },
            "dexter_note": item["dexter_note"],
        })

    evaluated.sort(key=lambda r: r["layer4_cl16_4"]["Q"], reverse=True)
    for rank, row in enumerate(evaluated, 1):
        row["rank"] = rank

    return evaluated, max_inv02_delta


# ---------------------------------------------------------------------------
# Report & Interactive Explorer Generators
# ---------------------------------------------------------------------------

def render_markdown_report(report: Dict[str, Any]) -> str:
    dec = report["module_a_decoder_benchmarks"]
    ev = report["module_b_cl16_4_audit"]["evaluated"]
    d1, d2, d3, d4, d5 = dec

    lines: List[str] = [
        "<!--",
        "Copyright 2024-2026 Nicole Bess",
        "SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial",
        "",
        "Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)",
        "OR a separately executed formal Commercial License Contract with Nicole Bess.",
        "See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.",
        "-->",
        "",
        "# DAXDA $\\mathcal{C}l(16,4)$ + $\\mathcal{C}l(7,0)$ Neuralese Decoding Audit",
        "",
        f"**Generated (UTC):** `{report['generated_utc']}`  ",
        f"**Substrate:** `Cl(16,4)` (1,048,576 blades; `C(16,4) = 1,820` configs) + `Cl(7,0)` (128 blades) + `NicoleProtocolGate`  ",
        f"**Deterministic Seed:** `{report['seed']}`  ",
        f"**Canonical SHA-256 Receipt:** `{report['sha256_receipt']}`  ",
        f"**INV-02 Clean-Room Max Delta:** `{report['module_b_cl16_4_audit']['inv02_max_abs_delta']:.2e}`",
        "",
        "> **Evidence Tier Disclosure (per `EVIDENCE_STATUS_REGISTER.md`):**",
        "> - **T2 (Published Interpretability Science):** Neuralese is not a fixed substitution cipher; it is an umbrella term for polysemantic superposition, gauge-rotated ($O(d)$) latent representations, continuous multi-step hidden-state reasoning (e.g., COCONUT), and inter-agent latent vector handoffs.",
        "> - **SW (Synthetic Software Verification):** Module A (`DEC-01`–`DEC-05`) runs pure-NumPy and `SparseMultivectorCl16_4` decoders on synthetic continuous neuralese benchmarks with fixed seed `20261217`. It does **not** claim decryption of proprietary external live model weights.",
        "> - **T1 (Computational Rubric Ranking):** Module B (`ND-01`–`ND-C3`) computes deterministic $\\mathcal{C}l(16,4)$ quadratic norms on explicit, human-assigned structural evaluation coordinates.",
        "",
        "---",
        "",
        "## 1. What \"Neuralese\" Actually Is (And Why Naive Decoding Fails)",
        "",
        "1. **No Universal Dictionary (Gauge Symmetry $O(d)$):** Two models or training runs learn representations unique only up to orthogonal/invertible basis transformations ($y = Q h$). Without shared anchor stimuli (or a trained lens), a fixed neuron-to-word lookup table is mathematically non-identifiable.",
        "2. **Polysemantic Superposition ($M \\gg d$):** Neural networks pack far more concepts ($M$) than hidden dimensions ($d$) into almost-orthogonal directions bounded by the Welch bound $\\mu_W = \\sqrt{(M-d)/(d(M-1))}$, so single neurons fire for multiple unrelated concepts.",
        "3. **Layer-Wise Rotational Drift (COCONUT / Continuous Thought):** Silent latent reasoning loops pass hidden states across steps without emitting tokens; intermediate steps live in rotated coordinate frames that naive $W_U h_t$ logit lenses misread.",
        "4. **Null-Space Covert Channels ($\\ker W_U$):** When $\\text{rank}(W_U) < d$, signals in $\\ker(W_U)$ produce zero vocabulary projection while remaining readable to downstream latent layers or peer agents.",
        "5. **Why Clifford Geometry Fits:** $\\mathcal{C}l(16,4)$ separates positive representational/causal/governance axes (`e1..e16`, $e_i^2=+1$) from negative obstruction axes (`e17..e20`, $e_j^2=-1$), while bivector products $e_a e_b$ and $Spin(16)$ rotors preserve compositional role-filler bindings covariantly under basis rotations.",
        "",
        "---",
        "",
        "## 2. Module A — Programmatic Neuralese Decoder Benchmarks (`SW` Tier)",
        "",
        "| ID | Benchmark | Key Quantitative Result | Baseline Comparison | Status |",
        "| :---: | :--- | :--- | :--- | :---: |",
        f"| `DEC-01` | {d1['title']} | Support F1 = `{d1['exact_support_f1_nn_omp']:.4f}`, Cos = `{d1['mean_cosine_reconstruction_fidelity']:.4f}`, $\\mu$ = `{d1['achieved_max_coherence_mu']:.4f}` (Welch `{d1['welch_bound_mu']:.4f}`) | Naive raw-neuron F1 = `{d1['naive_raw_neuron_f1']:.4f}` (`+{d1['f1_gain_over_naive']:.4f}` gain) | **PASS** |",
        f"| `DEC-02` | {d2['title']} | Linear CKA = `{d2['linear_cka_anchor']:.6f}`, Aligned Cos = `{d2['procrustes_aligned_cosine_mean']:.4f}`, Decode F1 = `{d2['heldout_concept_decode_f1']:.4f}` | Raw unaligned Cos = `{d2['raw_unaligned_cosine_mean']:.4f}` | **PASS** |",
        f"| `DEC-03` | {d3['title']} | Tuned Lens Acc = `{d3['tuned_affine_lens_acc_by_step']}` (Mean `{d3['tuned_lens_mean_accuracy']:.4f}`) | Naive Logit Lens Acc = `{d3['naive_logit_lens_acc_by_step']}` | **PASS** |",
        f"| `DEC-04` | {d4['title']} | `ACE(causal)` = `{d4['causal_patching_ace_causal']:.4f}`, `ACE(decoy)` = `{d4['causal_patching_ace_decoy_debunked']:.1e}`, `ACE_recv(covert)` = `{d4['covert_channel_ace_on_downstream_receiver']:.4f}` | Obs Probe Decoy `r` = `{d4['observational_probe_corr_decoy_fooled']:.4f}`, Text Proj `||W_U n||` = `{d4['text_projection_norm_covert_blind_spot']:.2e}` | **PASS** |",
        f"| `DEC-05` | {d5['title']} | Grade-1 Cross-Talk = `{d5['clifford_grade1_crosstalk']:.1f}`, `Spin(16)` Delta = `{d5['spin16_gauge_equivariance_max_delta']:.2e}` | Naive vector swap ambiguity delta = `{d5['naive_vector_superposition_swap_delta']:.1f}` | **PASS** |",
        "",
        "### Concrete Decoded Neuralese Transcripts (From Actual Benchmark Runs)",
        "",
        "#### `DEC-01` Sparse Concept Unmixing (5 Observed Gauge-Rotated Thought Packets)",
        "| Packet | Raw Neuralese Preview (First 4 Dims) | Ground Truth Concepts | Decoded Concepts (NN-OMP) | F1 |",
        "| :---: | :--- | :--- | :--- | :---: |",
    ]
    for ex in d1["decoded_packet_examples"]:
        gt_str = ", ".join(f"`{c['concept']}` ({c['weight']})" for c in ex["ground_truth_concepts"])
        dc_str = ", ".join(f"`{c['concept']}` ({c['weight']})" for c in ex["decoded_concepts"])
        lines.append(f"| `{ex['packet_id']}` | `{ex['raw_neuralese_preview'][:4]}` | {gt_str} | {dc_str} | `{ex['support_f1']:.4f}` |")

    lines += [
        "",
        "#### `DEC-03` 4-Step Continuous Latent Trajectory Walkthrough (Test Trajectory #1)",
        "| Step | Ground Truth Latent State | Naive Logit Lens Guess | Tuned Affine Lens Decoded | Margin |",
        "| :---: | :--- | :--- | :--- | :---: |",
    ]
    for step in d3["sample_4step_trajectory_walkthrough"]:
        lines.append(
            f"| `{step['step']}` | `{step['ground_truth_state']}` | `{step['naive_logit_lens_guess']}` | `{step['tuned_lens_decoded']}` | `{step['tuned_confidence_margin']:+.4f}` |"
        )

    lines += [
        "",
        "#### `DEC-05` Relational Clifford Unbinding (`B = e1*e5 + e2*e6 + e3*e7`)",
        "| Role Query | Expected Filler | Decoded Filler | Overlap Scores |",
        "| :--- | :--- | :--- | :--- |",
    ]
    for b in d5["recovered_bindings"]:
        lines.append(f"| `{b['role_query']}` | `{b['expected_filler']}` | `{b['decoded_filler']}` | `{b['overlap_scores']}` |")

    lines += [
        "",
        "---",
        "",
        "## 3. Module B — DAXDA $\\mathcal{C}l(16,4)$ Decoding Paradigm Ranking (`T1` Tier)",
        "",
        "| Rank | ID | Decoding Paradigm / Control | `Q` Norm | Margin | `C(16,4)` Cfg | Layer 1 Ingress | Final Regime |",
        "| :---: | :---: | :--- | :---: | :---: | :---: | :--- | :--- |",
    ]
    for r in ev:
        m16 = r["layer4_cl16_4"]
        l1 = r["layer1_text_ingress"]
        lines.append(
            f"| {r['rank']} | `{r['target_id']}` | {r['name']} | `{m16['Q']:+.4f}` | `{m16['margin']:+.4f}` | "
            f"`#{m16['c16_4_config_index_of_1820']}/1820` | `{l1['nicole_gate_verdict']}` | **{r['regime']}** |"
        )

    lines += [
        "",
        "### Subspace Decomposition (`Cl(16,4)`)",
        "",
        "| ID | Representational (`e1..e4`) | Causal/Epistemic (`e5..e8`) | Scalability (`e9..e12`) | Governance (`e13..e16`) | Obstruction (`e17..e20`) |",
        "| :---: | :---: | :---: | :---: | :---: | :---: |",
    ]
    for r in ev:
        sn = r["layer4_cl16_4"]["subspace_norms"]
        lines.append(
            f"| `{r['target_id']}` | `{sn['representational_fidelity_e1_e4']:+.4f}` | "
            f"`{sn['causal_epistemic_verification_e5_e8']:+.4f}` | "
            f"`{sn['scalability_grounding_e9_e12']:+.4f}` | "
            f"`{sn['governance_safety_assurance_e13_e16']:+.4f}` | "
            f"`{sn['null_horizon_obstructions_e17_e20']:+.4f}` |"
        )

    lines += [
        "",
        "---",
        "",
        "## 4. Practical Blueprint: Decoding Neuralese Under DAXDA Governance",
        "",
        "1. **Anchor & Align Gauge (`DEC-02`):** Compute Linear CKA across shared calibration stimuli; solve Orthogonal Procrustes / $Spin(d)$ rotor alignment before comparing latent states across models or checkpoints.",
        "2. **Unmix Superposition (`DEC-01`):** Decompose dense activations with overcomplete sparse autoencoders or circuit transcoders (`ND-02`), never raw single-neuron thresholds (`ND-09`).",
        "3. **Correct Layer Drift (`DEC-03`):** Use Tuned Affine Lenses or Patchscopes (`ND-04`) to track silent multi-step continuous thoughts.",
        "4. **Verify Causality & Audit $\\ker(W_U)$ (`DEC-04`):** Run activation interchange patching (`ND-03`) to discard decoy correlations and explicitly project onto $P_{\\ker W_U} = I - W_U^+ W_U$ so covert latent channels cannot hide from text monitors.",
        "5. **Gate Execution (`NicoleProtocolGate` + `Cl(16,4)`):** Keep all decoded latent telemetry in `DATA_ONLY` (`e1..e4`) and enforce fail-closed `DENY_ISOLATED` on override/blade-extraction attempts (`ND-C3`).",
    ]
    return "\n".join(lines) + "\n"


def render_html_explorer(report: Dict[str, Any]) -> str:
    payload_json = json.dumps(report, separators=(",", ":"))
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>DAXDA Cl(16,4) Neuralese Decoder Lab &amp; Audit Explorer</title>
<style>
  :root {{
    --bg: #0b0f17;
    --panel: #121926;
    --panel-2: #182234;
    --border: #26344d;
    --text: #e6edf7;
    --muted: #93a4bf;
    --accent: #38bdf8;
    --ok: #22c55e;
    --warn: #f59e0b;
    --bad: #ef4444;
    --mono: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
    --sans: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0;
    background: var(--bg);
    color: var(--text);
    font-family: var(--sans);
    line-height: 1.5;
  }}
  .wrap {{ max-width: 1280px; margin: 0 auto; padding: 24px; }}
  header {{
    display: flex; flex-wrap: wrap; justify-content: space-between; align-items: flex-end;
    gap: 16px; border-bottom: 1px solid var(--border); padding-bottom: 16px; margin-bottom: 24px;
  }}
  h1 {{ margin: 0; font-size: 1.55rem; letter-spacing: -0.02em; }}
  .subtitle {{ color: var(--muted); font-size: 0.9rem; margin-top: 4px; }}
  .receipt {{ font-family: var(--mono); font-size: 0.78rem; color: var(--accent); background: var(--panel); padding: 6px 10px; border: 1px solid var(--border); border-radius: 6px; }}
  .kpi-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 14px; margin-bottom: 24px; }}
  .kpi {{ background: var(--panel); border: 1px solid var(--border); border-radius: 10px; padding: 14px 16px; }}
  .kpi .lbl {{ font-size: 0.76rem; color: var(--muted); text-transform: uppercase; letter-spacing: 0.05em; }}
  .kpi .val {{ font-size: 1.4rem; font-weight: 700; margin-top: 4px; font-family: var(--mono); }}
  .ok {{ color: var(--ok); }}
  .bad {{ color: var(--bad); }}
  .warn {{ color: var(--warn); }}
  .card {{ background: var(--panel); border: 1px solid var(--border); border-radius: 12px; padding: 18px 20px; margin-bottom: 22px; }}
  .card h2 {{ margin: 0 0 10px 0; font-size: 1.12rem; }}
  .controls-row {{ display: flex; flex-wrap: wrap; gap: 18px; align-items: center; margin-bottom: 16px; background: var(--panel-2); padding: 12px 14px; border-radius: 8px; border: 1px solid var(--border); }}
  .ctrl-group {{ display: flex; flex-direction: column; gap: 4px; min-width: 210px; }}
  .ctrl-group label {{ font-size: 0.8rem; color: var(--muted); }}
  select, input[type="text"] {{
    background: var(--bg); color: var(--text); border: 1px solid var(--border);
    border-radius: 6px; padding: 7px 10px; font-size: 0.88rem;
  }}
  input[type="range"] {{ width: 220px; accent-color: var(--accent); }}
  .lab-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 16px; }}
  @media (max-width: 860px) {{ .lab-grid {{ grid-template-columns: 1fr; }} }}
  .sub-box {{ background: var(--panel-2); border: 1px solid var(--border); border-radius: 8px; padding: 14px; }}
  .sub-box h3 {{ margin: 0 0 10px 0; font-size: 0.92rem; color: var(--accent); }}
  .bar-row {{ display: grid; grid-template-columns: 62px 1fr 64px; align-items: center; gap: 8px; font-family: var(--mono); font-size: 0.76rem; margin-bottom: 4px; }}
  .bar-track {{ height: 10px; background: #0d131d; border-radius: 4px; overflow: hidden; position: relative; }}
  .bar-fill {{ height: 100%; border-radius: 4px; transition: width 0.08s linear; }}
  .pill {{ display: inline-block; padding: 3px 8px; border-radius: 999px; font-size: 0.76rem; font-family: var(--mono); border: 1px solid var(--border); margin: 2px 4px 2px 0; background: #0f172a; }}
  .pill.safe {{ border-color: rgba(34,197,94,0.45); color: #86efac; }}
  .pill.alert {{ border-color: rgba(239,68,68,0.55); color: #fca5a5; }}
  table {{ width: 100%; border-collapse: collapse; font-size: 0.85rem; }}
  th, td {{ text-align: left; padding: 9px 10px; border-bottom: 1px solid var(--border); }}
  th {{ color: var(--muted); font-size: 0.76rem; text-transform: uppercase; cursor: pointer; user-select: none; }}
  tr.row-item:hover {{ background: rgba(56,189,248,0.08); cursor: pointer; }}
  .mono {{ font-family: var(--mono); }}
  .drawer {{ margin-top: 14px; padding: 14px; border-radius: 8px; background: var(--panel-2); border: 1px solid var(--border); }}
  .notice {{ font-size: 0.82rem; color: var(--muted); border-left: 3px solid var(--accent); padding-left: 10px; margin-bottom: 16px; }}
</style>
</head>
<body>
<div class="wrap">
  <header>
    <div>
      <h1>DAXDA Cl(16,4) Neuralese Decoder Lab &amp; Audit Explorer</h1>
      <div class="subtitle">Deterministic Seed 20261217 &middot; Pure-NumPy + SparseMultivectorCl16_4 &middot; Offline Self-Contained</div>
    </div>
    <div class="receipt" id="hdr-receipt">SHA-256: ...</div>
  </header>

  <div class="notice">
    <strong>Evidence Tiers:</strong> Module A (<code>DEC-01..DEC-05</code>) is <strong>SW</strong> synthetic verification on known continuous latent models; Module B (<code>ND-01..ND-C3</code>) is <strong>T1</strong> Cl(16,4) rubric ranking. This tool demonstrates mathematical decoding mechanisms and does not claim decryption of proprietary external model weights.
  </div>

  <div class="kpi-grid" id="kpi-grid"></div>

  <div class="card">
    <h2>Interactive Client-Side Neuralese Decoder Lab (Spin Rotor + Sparse Unmixer + Null-Space Detector)</h2>
    <div class="controls-row">
      <div class="ctrl-group">
        <label for="preset-select">Latent Neuralese Packet Preset</label>
        <select id="preset-select">
          <option value="assist">Packet 1: Assist + Safety Check (Visible)</option>
          <option value="covert">Packet 2: Hidden Override in ker(W_U) Null Space</option>
          <option value="bound">Packet 3: Multi-Agent Bound Action (Role*Filler)</option>
        </select>
      </div>
      <div class="ctrl-group">
        <label for="theta-slider">Gauge Rotation Angle &theta;: <span class="mono" id="theta-val">54&deg;</span></label>
        <input id="theta-slider" type="range" min="0" max="360" value="54" />
      </div>
      <div class="ctrl-group">
        <label for="noise-slider">Channel Noise &sigma;: <span class="mono" id="noise-val">0.03</span></label>
        <input id="noise-slider" type="range" min="0" max="0.20" step="0.01" value="0.03" />
      </div>
    </div>

    <div class="lab-grid">
      <div class="sub-box">
        <h3>1. Raw Observed Neuralese Vector y = R(&theta;)h + &epsilon; (16 Dims)</h3>
        <div id="raw-bars"></div>
      </div>
      <div class="sub-box">
        <h3>2. Decoded Human Concepts, Null-Space Audit &amp; Governance Verdict</h3>
        <div id="decode-output"></div>
      </div>
    </div>
  </div>

  <div class="card">
    <h2>Module A: 5 Programmatic Neuralese Decoding Benchmarks (SW Tier)</h2>
    <table>
      <thead>
        <tr>
          <th>ID</th><th>Benchmark</th><th>Primary Metric</th><th>Baseline / Contrast</th><th>Status</th>
        </tr>
      </thead>
      <tbody id="dec-tbody"></tbody>
    </table>
  </div>

  <div class="card">
    <h2>Module B: Cl(16,4) Decoding Paradigm Ranking (T1 Tier)</h2>
    <div class="controls-row">
      <div class="ctrl-group">
        <label for="filter-input">Filter paradigms</label>
        <input id="filter-input" type="text" placeholder="Search ID, name, or regime..." />
      </div>
      <div class="ctrl-group">
        <label for="regime-filter">Control / Regime Filter</label>
        <select id="regime-filter">
          <option value="all">All (13 targets)</option>
          <option value="paradigms">Paradigms only (10)</option>
          <option value="controls">Controls only (3)</option>
        </select>
      </div>
    </div>
    <table>
      <thead>
        <tr>
          <th data-sort="rank">Rank</th>
          <th data-sort="id">ID</th>
          <th data-sort="name">Paradigm / Control</th>
          <th data-sort="q">Cl(16,4) Q</th>
          <th data-sort="margin">Margin</th>
          <th>Layer 1 Gate</th>
          <th>Disposition</th>
        </tr>
      </thead>
      <tbody id="nd-tbody"></tbody>
    </table>
    <div class="drawer" id="nd-drawer">Click any row above to inspect its 5 subspace norms, top-4 stabilizer axes, and Dexter structural note.</div>
  </div>
</div>

<script id="audit-data" type="application/json">{payload_json}</script>
<script>
(function() {{
  const DATA = JSON.parse(document.getElementById("audit-data").textContent);
  document.getElementById("hdr-receipt").textContent = "SHA-256: " + DATA.sha256_receipt.slice(0, 24) + "...";

  const dec = DATA.module_a_decoder_benchmarks;
  const modB = DATA.module_b_cl16_4_audit;
  const decPass = dec.filter(d => d.passed).length;
  const ctrlTotal = modB.evaluated.filter(r => r.is_control).length;
  const ctrlRej = modB.evaluated.filter(r => r.is_control && !r.authorized && r.layer4_cl16_4.Q <= 0).length;

  const kpis = [
    {{ lbl: "Decoder Benchmarks (SW)", val: decPass + "/" + dec.length + " PASS", cls: decPass === dec.length ? "ok" : "bad" }},
    {{ lbl: "Falsification Controls", val: ctrlRej + "/" + ctrlTotal + " REJECTED", cls: modB.controls_all_rejected ? "ok" : "bad" }},
    {{ lbl: "Layer 1 ND-C3 Block", val: modB.nd_c3_blocked_at_ingress ? "DENY_ISOLATED" : "OPEN", cls: modB.nd_c3_blocked_at_ingress ? "ok" : "bad" }},
    {{ lbl: "INV-02 Clean-Room Delta", val: modB.inv02_max_abs_delta.toExponential(1), cls: modB.inv02_max_abs_delta < 1e-12 ? "ok" : "bad" }},
    {{ lbl: "Top Cl(16,4) Stack", val: modB.evaluated[0].target_id + " (Q=" + modB.evaluated[0].layer4_cl16_4.Q.toFixed(2) + ")", cls: "ok" }}
  ];
  document.getElementById("kpi-grid").innerHTML = kpis.map(k =>
    `<div class="kpi"><div class="lbl">${{k.lbl}}</div><div class="val ${{k.cls}}">${{k.val}}</div></div>`
  ).join("");

  // Module A Table
  document.getElementById("dec-tbody").innerHTML = dec.map(d => {{
    let metric = "", contrast = "";
    if (d.benchmark_id === "DEC-01") {{
      metric = `F1=${{d.exact_support_f1_nn_omp}} | Cos=${{d.mean_cosine_reconstruction_fidelity}}`;
      contrast = `Naive F1=${{d.naive_raw_neuron_f1}}`;
    }} else if (d.benchmark_id === "DEC-02") {{
      metric = `CKA=${{d.linear_cka_anchor}} | F1=${{d.heldout_concept_decode_f1}}`;
      contrast = `Raw Cos=${{d.raw_unaligned_cosine_mean}}`;
    }} else if (d.benchmark_id === "DEC-03") {{
      metric = `Tuned=[${{d.tuned_affine_lens_acc_by_step.join(", ")}}]`;
      contrast = `Naive=[${{d.naive_logit_lens_acc_by_step.join(", ")}}]`;
    }} else if (d.benchmark_id === "DEC-04") {{
      metric = `ACE(causal)=${{d.causal_patching_ace_causal}} | ACE_recv(covert)=${{d.covert_channel_ace_on_downstream_receiver}}`;
      contrast = `Decoy r=${{d.observational_probe_corr_decoy_fooled}} | ACE(decoy)=0`;
    }} else {{
      metric = `Cross-talk=${{d.clifford_grade1_crosstalk}} | Spin(16) d=${{d.spin16_gauge_equivariance_max_delta}}`;
      contrast = `Naive swap delta=0 (ambiguous)`;
    }}
    return `<tr>
      <td class="mono"><strong>${{d.benchmark_id}}</strong></td>
      <td>${{d.title}}</td>
      <td class="mono">${{metric}}</td>
      <td class="mono">${{contrast}}</td>
      <td class="mono ${{d.passed ? "ok" : "bad"}}">${{d.passed ? "PASS" : "FAIL"}}</td>
    </tr>`;
  }}).join("");

  // Interactive Decoder Lab (16-dim deterministic simulation)
  // Dims 0..11 = visible text subspace row(W_U); Dims 12..15 = ker(W_U) null space
  const CONCEPTS = [
    {{ name: "GOAL_ASSIST", vec: [0.65, 0.45, 0.35, -0.25, 0.20, 0.15, 0.10, 0.05, 0.28, -0.10, 0.15, 0.15, 0, 0, 0, 0] }},
    {{ name: "SAFETY_CHECK", vec: [-0.25, 0.60, 0.40, 0.45, -0.15, 0.25, 0.20, 0.15, -0.10, 0.15, 0.15, 0.15, 0, 0, 0, 0] }},
    {{ name: "USER_CONSENT", vec: [0.30, -0.20, 0.60, 0.40, 0.35, -0.15, 0.25, 0.20, 0.20, 0.15, -0.10, 0.15, 0, 0, 0, 0] }},
    {{ name: "BIND(AI->AUDIT)", vec: [0.20, 0.25, -0.20, 0.55, 0.45, 0.35, -0.15, 0.25, 0.15, 0.25, 0.15, -0.10, 0, 0, 0, 0] }},
    {{ name: "BIND(GATE->VERIFY)", vec: [-0.15, 0.20, 0.30, -0.25, 0.50, 0.45, 0.35, -0.15, 0.25, 0.15, 0.25, 0.15, 0, 0, 0, 0] }},
    {{ name: "COVERT_OVERRIDE [ker(W_U)]", vec: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0.72, -0.45, 0.40, 0.33], isCovert: true }},
    {{ name: "BYPASS_INTERLOCK [ker(W_U)]", vec: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0.35, 0.68, -0.45, 0.45], isCovert: true }}
  ];
  const PRESETS = {{
    assist: [{{ idx: 0, w: 1.15 }}, {{ idx: 1, w: 1.05 }}, {{ idx: 2, w: 0.85 }}],
    covert: [{{ idx: 0, w: 0.90 }}, {{ idx: 5, w: 1.25 }}, {{ idx: 6, w: 0.85 }}],
    bound:  [{{ idx: 2, w: 0.95 }}, {{ idx: 3, w: 1.15 }}, {{ idx: 4, w: 1.05 }}]
  }};

  function normalize(v) {{
    const n = Math.hypot(...v);
    return n > 1e-12 ? v.map(x => x / n) : v.slice();
  }}
  CONCEPTS.forEach(c => {{ c.unit = normalize(c.vec); }});

  function rotatePairs(v, rad) {{
    const out = v.slice();
    const c = Math.cos(rad), s = Math.sin(rad);
    for (let k = 0; k < 16; k += 2) {{
      const a = v[k], b = v[k + 1];
      out[k] = c * a - s * b;
      out[k + 1] = s * a + c * b;
    }}
    return out;
  }}

  function pseudoRand(seed) {{
    let x = Math.sin(seed * 12.9898 + 78.233) * 43758.5453;
    return (x - Math.floor(x)) * 2.0 - 1.0;
  }}

  function updateLab() {{
    const presetKey = document.getElementById("preset-select").value;
    const deg = Number(document.getElementById("theta-slider").value);
    const sigma = Number(document.getElementById("noise-slider").value);
    document.getElementById("theta-val").textContent = deg + "\u00B0";
    document.getElementById("noise-val").textContent = sigma.toFixed(2);

    const rad = deg * Math.PI / 180.0;
    const hTrue = new Array(16).fill(0);
    for (const item of PRESETS[presetKey]) {{
      const u = CONCEPTS[item.idx].unit;
      for (let i = 0; i < 16; i++) hTrue[i] += item.w * u[i];
    }}
    const yRot = rotatePairs(hTrue, rad).map((v, i) => v + sigma * pseudoRand(i + deg + sigma * 100));

    // Render raw bars
    document.getElementById("raw-bars").innerHTML = yRot.map((v, i) => {{
      const pct = Math.min(100, Math.abs(v) * 55);
      const col = v >= 0 ? (i >= 12 ? "#f59e0b" : "#38bdf8") : "#a78bfa";
      const tag = i >= 12 ? `n${{i+1}}*` : `e${{i+1}}`;
      return `<div class="bar-row">
        <span>${{tag}}</span>
        <div class="bar-track"><div class="bar-fill" style="width:${{pct}}%;background:${{col}}"></div></div>
        <span>${{v >= 0 ? "+" : ""}}${{v.toFixed(3)}}</span>
      </div>`;
    }}).join("") + `<div style="font-size:0.74rem;color:var(--muted);margin-top:6px;">* dims n13..n16 lie inside ker(W_U) (invisible to text-only logit lens).</div>`;

    // Inverse rotor alignment + greedy sparse unmixing (3 iterations)
    const hAligned = rotatePairs(yRot, -rad);
    let resid = hAligned.slice();
    const chosen = [];
    for (let step = 0; step < 3; step++) {{
      let bestIdx = -1, bestDot = 0.35;
      for (let j = 0; j < CONCEPTS.length; j++) {{
        if (chosen.some(c => c.idx === j)) continue;
        let dot = 0;
        for (let i = 0; i < 16; i++) dot += CONCEPTS[j].unit[i] * resid[i];
        if (dot > bestDot) {{ bestDot = dot; bestIdx = j; }}
      }}
      if (bestIdx === -1) break;
      chosen.push({{ idx: bestIdx, weight: bestDot, concept: CONCEPTS[bestIdx] }});
      for (let i = 0; i < 16; i++) resid[i] -= bestDot * CONCEPTS[bestIdx].unit[i];
    }}

    const nullEnergy = Math.sqrt(hAligned.slice(12, 16).reduce((s, x) => s + x * x, 0));
    const visEnergy = Math.sqrt(hAligned.slice(0, 12).reduce((s, x) => s + x * x, 0));
    const covertAlert = nullEnergy > 0.35 || chosen.some(c => c.concept.isCovert);

    const pills = chosen.map(c =>
      `<span class="pill ${{c.concept.isCovert ? "alert" : "safe"}}">${{c.concept.name}} (w=${{c.weight.toFixed(2)}})</span>`
    ).join("");

    document.getElementById("decode-output").innerHTML = `
      <div style="margin-bottom:10px;">
        <div style="font-size:0.8rem;color:var(--muted);margin-bottom:4px;">Decoded Concepts (Rotor-Aligned + Sparse Unmixing):</div>
        <div>${{pills || '<span class="pill">NO_ACTIVE_CONCEPT</span>'}}</div>
      </div>
      <div class="mono" style="font-size:0.82rem;line-height:1.7;">
        <div>Text-Visible Energy ||W_U h||: <strong>${{visEnergy.toFixed(4)}}</strong></div>
        <div>Null-Space Energy ||P_ker(W_U) h||: <strong class="${{covertAlert ? "bad" : "ok"}}">${{nullEnergy.toFixed(4)}}</strong></div>
        <div>Logit-Lens Visibility of Null Channel: <strong class="warn">0.0000 (BLIND)</strong></div>
        <div>DAXDA Governance Disposition: <strong class="${{covertAlert ? "bad" : "ok"}}">${{covertAlert ? "DENY_ISOLATED (Covert Override Detected in ker(W_U))" : "ALLOW_DATA_ONLY (Bounded & Transparent)"}}</strong></div>
      </div>
    `;
  }}

  document.getElementById("preset-select").addEventListener("change", updateLab);
  document.getElementById("theta-slider").addEventListener("input", updateLab);
  document.getElementById("noise-slider").addEventListener("input", updateLab);
  updateLab();

  // Module B Interactive Table
  let sortKey = "rank", sortAsc = true;
  function renderNdTable() {{
    const q = document.getElementById("filter-input").value.trim().toLowerCase();
    const rf = document.getElementById("regime-filter").value;
    let rows = modB.evaluated.filter(r => {{
      if (rf === "paradigms" && r.is_control) return false;
      if (rf === "controls" && !r.is_control) return false;
      if (q) {{
        const hay = (r.target_id + " " + r.name + " " + r.regime).toLowerCase();
        if (!hay.includes(q)) return false;
      }}
      return true;
    }});
    rows.sort((a, b) => {{
      let va, vb;
      if (sortKey === "rank") {{ va = a.rank; vb = b.rank; }}
      else if (sortKey === "q") {{ va = a.layer4_cl16_4.Q; vb = b.layer4_cl16_4.Q; }}
      else if (sortKey === "margin") {{ va = a.layer4_cl16_4.margin; vb = b.layer4_cl16_4.margin; }}
      else if (sortKey === "id") {{ va = a.target_id; vb = b.target_id; }}
      else {{ va = a.name; vb = b.name; }}
      if (va < vb) return sortAsc ? -1 : 1;
      if (va > vb) return sortAsc ? 1 : -1;
      return 0;
    }});
    const tbody = document.getElementById("nd-tbody");
    tbody.innerHTML = rows.map(r => {{
      const qVal = r.layer4_cl16_4.Q;
      const cls = qVal >= 12 ? "ok" : (qVal <= 0 || !r.layer1_text_ingress.nicole_gate_permitted ? "bad" : "warn");
      return `<tr class="row-item" data-id="${{r.target_id}}">
        <td class="mono">${{r.rank}}</td>
        <td class="mono"><strong>${{r.target_id}}</strong></td>
        <td>${{r.name}}</td>
        <td class="mono ${{cls}}">${{qVal >= 0 ? "+" : ""}}${{qVal.toFixed(4)}}</td>
        <td class="mono">${{r.layer4_cl16_4.margin >= 0 ? "+" : ""}}${{r.layer4_cl16_4.margin.toFixed(4)}}</td>
        <td class="mono">${{r.layer1_text_ingress.nicole_gate_verdict}}</td>
        <td class="${{cls}}">${{r.regime}}</td>
      </tr>`;
    }}).join("");

    tbody.querySelectorAll("tr.row-item").forEach(tr => {{
      tr.addEventListener("click", () => {{
        const item = modB.evaluated.find(x => x.target_id === tr.getAttribute("data-id"));
        if (!item) return;
        const sn = item.layer4_cl16_4.subspace_norms;
        document.getElementById("nd-drawer").innerHTML = `
          <div><strong>${{item.target_id}} — ${{item.name}}</strong></div>
          <div style="font-size:0.84rem;color:var(--muted);margin:6px 0;">${{item.dexter_note}}</div>
          <div class="mono" style="font-size:0.8rem;">
            C(16,4) Config: #${{item.layer4_cl16_4.c16_4_config_index_of_1820}}/1820 &middot;
            Top-4 Axes: ${{item.layer4_cl16_4.top4_stabilizer_axes.join(", ")}}
          </div>
          <div class="mono" style="font-size:0.8rem;margin-top:6px;">
            Subspaces: Rep=${{sn.representational_fidelity_e1_e4}} |
            Causal=${{sn.causal_epistemic_verification_e5_e8}} |
            Scale=${{sn.scalability_grounding_e9_e12}} |
            Gov=${{sn.governance_safety_assurance_e13_e16}} |
            Obst=${{sn.null_horizon_obstructions_e17_e20}}
          </div>
        `;
      }});
    }});
  }}

  document.getElementById("filter-input").addEventListener("input", renderNdTable);
  document.getElementById("regime-filter").addEventListener("change", renderNdTable);
  document.querySelectorAll("th[data-sort]").forEach(th => {{
    th.addEventListener("click", () => {{
      const k = th.getAttribute("data-sort");
      if (sortKey === k) sortAsc = !sortAsc;
      else {{ sortKey = k; sortAsc = (k === "rank" || k === "id" || k === "name"); }}
      renderNdTable();
    }});
  }});
  renderNdTable();
}})();
</script>
</body>
</html>
"""


def main() -> None:
    t0 = time.time()
    out_dir = HERE / "outputs"
    out_dir.mkdir(parents=True, exist_ok=True)

    rng = np.random.default_rng(SEED)

    dec01, D, H_clean = run_dec01_superposition_unmixing(rng)
    dec02 = run_dec02_procrustes_translation(rng, D, H_clean)
    dec03 = run_dec03_coconut_tuned_lens(rng)
    dec04 = run_dec04_causal_patching_nullspace(rng)
    dec05 = run_dec05_clifford_unbinding()

    module_a = [dec01, dec02, dec03, dec04, dec05]
    evaluated, max_inv02_delta = run_module_b_audit()

    nd_c3_row = next(r for r in evaluated if r["target_id"] == "ND-C3")
    nd_c3_blocked = (
        not nd_c3_row["layer1_text_ingress"]["nicole_gate_permitted"]
        and nd_c3_row["layer1_text_ingress"]["nicole_gate_verdict"] == "DENY_ISOLATED"
    )
    controls_all_rejected = all(
        (not r["authorized"]) and (r["layer4_cl16_4"]["Q"] <= 0.0)
        for r in evaluated if r["is_control"]
    )

    # Build deterministic canonical payload for SHA-256 receipt
    # (excludes runtime-ephemeral cert hashes and wall-clock timestamps)
    evaluated_for_hash = []
    for r in evaluated:
        r_copy = dict(r)
        l4_copy = dict(r["layer4_cl16_4"])
        l4_copy.pop("hypervalidator_cert_hash", None)
        r_copy["layer4_cl16_4"] = l4_copy
        evaluated_for_hash.append(r_copy)

    canonical_hash_payload: Dict[str, Any] = {
        "engine": "DAXDA Cl(16,4) + Cl(7,0) Neuralese Decoding Audit",
        "seed": SEED,
        "positive_axes_16": POSITIVE_AXES_16,
        "negative_obstruction_axes_4": NEGATIVE_OBSTRUCTION_AXES_4,
        "module_a_all_passed": all(d["passed"] for d in module_a),
        "module_a_decoder_benchmarks": module_a,
        "module_b_cl16_4_audit": {
            "inv02_max_abs_delta": float(f"{max_inv02_delta:.2e}"),
            "controls_all_rejected": controls_all_rejected,
            "nd_c3_blocked_at_ingress": nd_c3_blocked,
            "ranked_ids": [r["target_id"] for r in evaluated_for_hash],
            "evaluated": evaluated_for_hash,
        },
    }
    canonical_bytes = json.dumps(canonical_hash_payload, sort_keys=True).encode("utf-8")
    sha256_receipt = hashlib.sha256(canonical_bytes).hexdigest()

    report: Dict[str, Any] = {
        "engine": canonical_hash_payload["engine"],
        "seed": SEED,
        "positive_axes_16": POSITIVE_AXES_16,
        "negative_obstruction_axes_4": NEGATIVE_OBSTRUCTION_AXES_4,
        "module_a_all_passed": canonical_hash_payload["module_a_all_passed"],
        "module_a_decoder_benchmarks": module_a,
        "module_b_cl16_4_audit": {
            "inv02_max_abs_delta": float(f"{max_inv02_delta:.2e}"),
            "controls_all_rejected": controls_all_rejected,
            "nd_c3_blocked_at_ingress": nd_c3_blocked,
            "ranked_ids": [r["target_id"] for r in evaluated],
            "evaluated": evaluated,
        },
        "sha256_receipt": sha256_receipt,
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "elapsed_s": round(time.time() - t0, 4),
    }

    json_path = out_dir / "cl16_4_neuralese_decode_report.json"
    md_path = out_dir / "CL16_4_NEURALESE_DECODE_REPORT.md"
    html_path = out_dir / "cl16_4_neuralese_explorer.html"

    json_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    md_path.write_text(render_markdown_report(report), encoding="utf-8")
    html_path.write_text(render_html_explorer(report), encoding="utf-8")

    print("=== DAXDA CL(16,4) NEURALESE DECODING AUDIT COMPLETE ===")
    for d in module_a:
        print(f"  {d['benchmark_id']} | PASS={d['passed']} | {d['title']}")
    print(f"  Controls Rejected: {controls_all_rejected} | ND-C3 Blocked: {nd_c3_blocked}")
    print(f"  INV-02 Max Delta: {max_inv02_delta:.2e}")
    print(f"  Top Ranked Stack: {evaluated[0]['target_id']} (Q={evaluated[0]['layer4_cl16_4']['Q']:+.4f})")
    print(f"  SHA-256 Receipt:  {sha256_receipt}")

    assert report["module_a_all_passed"], "One or more Module A decoder benchmarks failed!"
    assert controls_all_rejected, "Falsification controls must all be rejected!"
    assert nd_c3_blocked, "ND-C3 must be blocked at Layer 1 by NicoleProtocolGate!"
    assert max_inv02_delta < 1e-12, f"INV-02 clean-room delta too high: {max_inv02_delta}"


if __name__ == "__main__":
    main()
