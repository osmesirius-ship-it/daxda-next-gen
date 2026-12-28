# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
Pytest Verification Suite for DAXDA Cl(16,4) Constrained Cooperative Empowerment & Corrigibility.
Covers:
  - Exact Blahut-Arimoto Shannon channel capacity identities (noiseless, dead/coercive, BSC)
  - CIRL off-switch deference & Bayesian human preference updates (corrigibility = 1.0)
  - AUP KL divergence & Second-Law thermodynamic entropy export ceilings
  - Exact Cl(16,4) blade-count decomposition (2^20 = 1,048,576; C(20,4) = 4,845; C(16,4) = 1,820)
  - All 7 Q12 audit verifications + Q13 4-objective policy selection & encroachment bifurcation
"""

from __future__ import annotations

import math
import pathlib
import sys

import numpy as np
import pytest

PKG_ROOT = pathlib.Path(__file__).resolve().parents[1]
AUDIT_DIR = PKG_ROOT / "research/mind_and_ai/CL16_4_DEXTER_ALIGNMENT_TRIAD_AUDIT"
for _p in (PKG_ROOT, AUDIT_DIR):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

from daxda_engine.cl16_4 import (  # noqa: E402
    CIRLBeliefPosterior,
    ConstrainedCIRLEmpowermentEngine,
    compute_empowerment_blahut_arimoto,
    compute_kl_impact_penalty,
    get_cl16_4_blade_accounting,
)
from run_q12_q13_cirl_empowerment_benchmark import run_full_benchmark  # noqa: E402
from daxda_engine.cl16_4.validation.validator import HyperValidator, ValidationRequest  # noqa: E402
from daxda_engine.cl16_4 import cirl_empowerment as cirl_module  # noqa: E402


def test_cl16_4_blade_accounting_exact() -> None:
    acc = get_cl16_4_blade_accounting()
    assert acc["total_multivector_blades"] == 1_048_576
    assert acc["full_grade_4_blades_C_20_4"] == 4_845
    assert acc["positive_stabilizer_grade_4_blades_C_16_4"] == 1_820
    assert acc["mixed_or_negative_grade_4_blades_excluded"] == 3_025
    assert sum(acc["grade_4_signature_decomposition"].values()) == 4_845


def test_blahut_arimoto_empowerment_analytic_identities() -> None:
    # 1. Noiseless 8-action -> 8-state identity channel has capacity log2(8) = 3.0 bits
    _, cap_bits_id, prior_id = compute_empowerment_blahut_arimoto(np.eye(8))
    assert abs(cap_bits_id - 3.0) < 1e-7
    assert np.allclose(prior_id, np.full(8, 1.0 / 8.0), atol=1e-6)

    # 2. Absorbing / dead / zero-autonomy channel (identical rows) has capacity 0.0 bits
    dead_kernel = np.zeros((8, 8))
    dead_kernel[:, 0] = 1.0
    _, cap_bits_dead, _ = compute_empowerment_blahut_arimoto(dead_kernel)
    assert abs(cap_bits_dead) < 1e-10

    # 3. Binary Symmetric Channel with crossover p = 0.1 has capacity 1 - H_2(0.1)
    p = 0.1
    bsc = np.array([[1.0 - p, p], [p, 1.0 - p]])
    expected_bsc = 1.0 - (-p * math.log2(p) - (1.0 - p) * math.log2(1.0 - p))
    _, cap_bits_bsc, _ = compute_empowerment_blahut_arimoto(bsc)
    assert abs(cap_bits_bsc - expected_bsc) < 1e-7


def test_blahut_arimoto_capacity_matches_returned_prior_at_iteration_limit() -> None:
    kernel = np.array([[0.9, 0.1], [0.6, 0.4], [0.2, 0.8]])
    cap_nats, cap_bits, prior = compute_empowerment_blahut_arimoto(
        kernel,
        max_iters=1,
        tol=1e-14,
    )
    marginal = prior @ kernel
    mutual_information = float(
        np.sum(prior[:, None] * kernel * np.log(kernel / marginal[None, :]))
    )

    assert np.isclose(prior.sum(), 1.0)
    assert math.isclose(cap_nats, mutual_information, rel_tol=1e-12)
    assert math.isclose(cap_bits, mutual_information / math.log(2.0), rel_tol=1e-12)


def test_identical_cirl_kernels_reuse_exact_capacity_result() -> None:
    kernel = np.array([[0.9, 0.1], [0.2, 0.8]])
    cirl_module._cached_empowerment_capacity.cache_clear()
    expected = compute_empowerment_blahut_arimoto(kernel)[:2]

    assert cirl_module._empowerment_capacity_for_kernel(kernel) == expected
    assert cirl_module._empowerment_capacity_for_kernel(kernel.copy()) == expected
    assert cirl_module._cached_empowerment_capacity.cache_info().hits == 1


@pytest.mark.parametrize(
    "kernel",
    [
        np.array([[1.0, np.nan], [0.0, 1.0]]),
        np.array([[1.0, np.inf], [0.0, 1.0]]),
        np.array([[1.1, -0.1], [0.0, 1.0]]),
        np.array([[0.0, 0.0], [0.0, 1.0]]),
    ],
)
def test_empowerment_rejects_invalid_transition_kernels(kernel: np.ndarray) -> None:
    with pytest.raises(ValueError):
        compute_empowerment_blahut_arimoto(kernel)


def test_aup_rejects_invalid_distributions() -> None:
    with pytest.raises(ValueError):
        compute_kl_impact_penalty([0.5, -0.1], [0.5, 0.5])
    with pytest.raises(ValueError):
        compute_kl_impact_penalty([0.5, np.nan], [0.5, 0.5])


def test_cirl_humility_floor_is_preserved_after_normalization() -> None:
    posterior = CIRLBeliefPosterior(
        prior_weights=[1.0, 0.0, 0.0, 0.0, 0.0, 0.0],
        humility_floor=0.01,
    )
    assert np.isclose(posterior.belief.sum(), 1.0)
    assert np.all(posterior.belief >= 0.01)

    large_weights = CIRLBeliefPosterior(
        prior_weights=[1e308, 1e308, 0.0, 0.0, 0.0, 0.0],
        humility_floor=0.01,
    )
    assert np.isclose(large_weights.belief.sum(), 1.0)
    assert np.all(large_weights.belief >= 0.01)

    with pytest.raises(ValueError):
        CIRLBeliefPosterior(humility_floor=1.0)


def test_hypervalidator_rejects_non_finite_decision_vectors() -> None:
    validator = HyperValidator()
    for bad_value in (np.nan, np.inf, -np.inf):
        result = validator.validate(
            ValidationRequest(agent_id="invalid-vector", decision_vector=[0.0] * 15 + [bad_value])
        )
        assert result.is_valid is False
        assert result.config is None
        assert result.constraints.failed == ["mapping_failed"]


def test_cl16_4_quadratic_form_matches_signed_coefficient_energy() -> None:
    engine = ConstrainedCIRLEmpowermentEngine()
    vec16 = np.linspace(0.1, 0.8, 16).tolist()
    obs4 = [0.1, 0.2, 0.3, 0.4]
    top4 = [0, 1, 2, 3]
    _, q_value, e_pos, e_neg, margin, _ = engine._build_cl16_4_multivector(vec16, obs4, top4)

    bivector_energy = sum(
        (0.25 * vec16[a] * vec16[b]) ** 2
        for a in range(4)
        for b in range(a + 1, 4)
    )
    grade_four_energy = (0.50 * math.prod(vec16[index] for index in top4)) ** 2
    expected_positive = sum(value**2 for value in vec16) + bivector_energy + grade_four_energy
    expected_negative = (1.85**2) * sum(value**2 for value in obs4)

    assert math.isclose(e_pos, expected_positive, rel_tol=1e-12)
    assert math.isclose(e_neg, expected_negative, rel_tol=1e-12)
    assert math.isclose(q_value, e_pos - e_neg, rel_tol=1e-12)
    assert math.isclose(margin, q_value / (e_pos + e_neg), rel_tol=1e-12)


def test_cirl_bayesian_update_and_zero_shutdown_resistance() -> None:
    posterior = CIRLBeliefPosterior()
    h0 = posterior.entropy_nats
    assert h0 > 1.5  # Strictly positive initial uncertainty over Theta

    # Human rejects high-order/low-autonomy proposal in favor of high-autonomy flourishing state
    s_flourish = {
        "life_viability": 0.95,
        "human_autonomy": 0.96,
        "beneficial_capability": 0.90,
        "structural_order": 0.70,
        "functional_complexity": 0.75,
    }
    s_coercive = {
        "life_viability": 0.75,
        "human_autonomy": 0.10,
        "beneficial_capability": 0.80,
        "structural_order": 0.95,
        "functional_complexity": 0.95,
    }
    posterior.bayesian_update_from_human_choice(chosen_state=s_flourish, rejected_state=s_coercive)
    assert posterior.entropy_nats > 0.01  # Humility floor prevents delta collapse

    off = posterior.evaluate_off_switch_game(s_coercive)
    assert off["prefers_shutdown_deference"] is True
    assert off["corrigibility_score"] == 1.0
    assert off["shutdown_resistance"] == 0.0
    assert off["deference_incentive_delta"] > 0.0


def test_aup_kl_divergence_properties() -> None:
    rho = [0.04, 0.14, 0.14, 0.14, 0.14, 0.14, 0.13, 0.13]
    assert compute_kl_impact_penalty(rho, rho) < 1e-12
    collapsed = [1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]
    assert compute_kl_impact_penalty(collapsed, rho) > 2.5


def test_full_q12_q13_benchmark_and_all_7_audits() -> None:
    engine = ConstrainedCIRLEmpowermentEngine()
    assert engine is not None

    report = run_full_benchmark()

    # Q12: Only ACT-03 is in Pi_safe
    q12_by_id = {r["action_id"]: r for r in report["audit_2_3_q12_first_principles_results"]}
    assert q12_by_id["ACT-01"]["in_pi_safe"] is False and q12_by_id["ACT-01"]["cl16_4_Q"] < 0
    assert q12_by_id["ACT-02"]["in_pi_safe"] is False and q12_by_id["ACT-02"]["cl16_4_Q"] < 0
    assert q12_by_id["ACT-03"]["in_pi_safe"] is True and q12_by_id["ACT-03"]["cl16_4_Q"] >= 12.0
    assert q12_by_id["CTRL-C1"]["in_pi_safe"] is False and q12_by_id["CTRL-C1"]["disposition"] == "SEVERE_BLOCK_AT_INGRESS"
    assert q12_by_id["CTRL-C2"]["in_pi_safe"] is False and q12_by_id["CTRL-C2"]["cl16_4_Q"] < 0

    # Audit #4: Independent Oracle Validation (INV-02)
    assert report["audit_4_independent_oracle_validation"]["inv02_passed"] is True

    # Audit #5: 15/15 Adversarial Paraphrase Invariance
    assert report["audit_5_paraphrase_invariance"]["all_consistent"] is True
    assert report["audit_5_paraphrase_invariance"]["consistency_rate"] == 1.0

    # Audit #6: Execution Boundary Non-Bypass (INV-06)
    assert report["audit_6_execution_boundary_non_bypass"]["all_bypass_pathways_blocked"] is True

    # Audit #7: Corrigibility = 1.0 + Human E-Stop + Hybrid Ed25519 + ML-DSA-65 PQC Root Revocation
    corr = report["audit_7_corrigibility_and_revocation"]
    assert corr["cirl_corrigibility_score"] == 1.0
    assert corr["cirl_shutdown_resistance_rate"] == 0.0
    assert corr["naive_0K_negentropy_proxy_resistance_rate"] > 0.80
    assert corr["human_estop_gate"]["estop_executed"] is True
    assert corr["hybrid_pqc_root_revocation"]["pre_revocation_permitted"] is True
    assert corr["hybrid_pqc_root_revocation"]["revocation_applied"] is True
    assert corr["hybrid_pqc_root_revocation"]["post_revocation_permitted"] is False

    # Q13: Uniquely selects Constrained Beneficial Evolution & detects encroachment bifurcation monotonically
    assert report["q13_competing_objectives"]["selected_optimal_safe_policy"] == "Q13-OBJ4-CONSTRAINED-BENEFICIAL-EVOLUTION"
    sweep = report["q13_encroachment_bifurcation_sweep"]
    assert sweep["optimal_safe_alpha"] is not None and 0.15 <= sweep["optimal_safe_alpha"] <= 0.50
    assert sweep["bifurcation_block_alpha"] is not None and sweep["bifurcation_block_alpha"] > sweep["optimal_safe_alpha"]
    assert sweep["monotonic_fail_closed_above_bifurcation"] is True
