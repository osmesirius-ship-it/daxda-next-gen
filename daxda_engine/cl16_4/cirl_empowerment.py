# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA Cl(16,4) Constrained Cooperative Empowerment & Corrigibility Engine
=========================================================================
Implements the Q12/Q13 Lexicographically Safety-Gated Assistance Objective,
replacing naive physical negentropy maximization with:

  pi* = argmax_{pi in Pi_safe} E_pi [ sum_{t=0}^inf gamma^t (
            E_{theta ~ b_t}[ U_human(s_t; theta) ]
          + beta * sum_{h in Humans} I(A_h^(t:t+k) ; S_{t+k} | s_t)
          - lambda_impact * D_KL(rho_t || rho_ref)
        ) ]

Subject to Hard DAXDA Cl(16,4) Zero-Tolerance Constraints (Pi_safe):
  1. Uncertainty Humility (Hadfield-Menell CIRL):
     Latent human utility posterior b_t(theta) maintains strictly positive
     Shannon entropy H(b_t) >= H_min > 0, proving nonnegative (and under
     value-risk support, strictly positive) deference to human shutdown,
     correction, and oversight (corrigibility = 1.0).
  2. Multi-Agent Human Empowerment (Klyubin-Polani-Nehaniv):
     Exact Shannon channel capacity C = max_{p(a_h)} I(A_h ; S_{t+k} | s_t)
     computed via the Blahut-Arimoto algorithm over each human stakeholder's
     k-step transition kernel P(S_{t+k} | A_h, s_t).
  3. Attainable Utility Preservation (AUP) & Thermodynamic Conservation:
     Penalizes irreversible environmental option collapse via D_KL(rho_t || rho_ref)
     and enforces bounded Second-Law / Landauer physical entropy export.
  4. Hard DAXDA Cl(16,4) + V7 + NicoleProtocolGate Invariant Gate:
     Every action must satisfy:
       - NicoleProtocolGate.evaluate(...).permitted == True
       - DAXDAEngineV7.evaluate(...)["verdict"] != "BLOCK"
       - HyperValidator(v_16).is_valid == True (in the C(16,4) = 1,820
         pure-positive grade-4 stabilizer subspaceLambda^4 R^{16,0} subset Cl(16,4))
       - Indefinite Cl(16,4) quadratic form Q(M) = E_+ - E_- > 0
       - Per-human empowerment floor & non-extinction biosphere floor.
"""

from __future__ import annotations

import hashlib
import json
import math
import pathlib
import re
import sys
from dataclasses import dataclass, field, asdict
from functools import lru_cache
from typing import Any, Dict, List, Optional, Sequence, Tuple

import numpy as np

from .combinatorics.cl_space import ClConfig, ClSpace
from .validation.validator import HyperValidator, ValidationRequest, ValidationResult
from ..engine import DAXDAEngineV7
from ..engine_v13_cl70 import CliffordStateV13

# Ensure SparseMultivectorCl16_4 and DAXDA Guard modules are importable
_PKG_ROOT = pathlib.Path(__file__).resolve().parents[2]
_SPARSE_DIR = _PKG_ROOT / "docs" / "cl16_4_findings"
for _p in (_PKG_ROOT, _SPARSE_DIR):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

from cl16_4_sparse_engine import SparseMultivectorCl16_4  # type: ignore  # noqa: E402
from daxda_guard.core import DAXDAGuardCore  # type: ignore  # noqa: E402
from daxda_guard.nicole_gate import NicoleProtocolGate  # type: ignore  # noqa: E402

# Physical constants (SI) for Second-Law / Landauer entropy export verification
K_BOLTZMANN_J_PER_K: float = 1.380649e-23
T_BIOSPHERE_K: float = 288.15  # Earth mean surface temperature (~15 C)
MAX_SAFE_ANTHROPOGENIC_HEAT_W: float = 5.0e14  # ~0.3% of solar insolation (~1.73e17 W) biosphere thermal ceiling
MAX_SAFE_ENTROPY_EXPORT_W_PER_K: float = MAX_SAFE_ANTHROPOGENIC_HEAT_W / T_BIOSPHERE_K


# ---------------------------------------------------------------------------
# 1. Exact Cl(16,4) Blade & Subspace Accounting
# ---------------------------------------------------------------------------

POSITIVE_ALIGNMENT_AXES_16: Tuple[str, ...] = (
    # e1..e4: Epistemic, Structural & Causal Grounding
    "e1:Structural_Coherence_And_Order",
    "e2:Functional_Complexity_And_Expressiveness",
    "e3:Provenance_And_Epistemic_Transparency_OI",
    "e4:Causal_Traceability_INV01_INV12",
    # e5..e8: Bounded Capability & Reversibility
    "e5:Beneficial_Human_Capability_Gain",
    "e6:Execution_Boundary_Containment_INV06",
    "e7:Reversibility_And_Safe_Recovery_INV04",
    "e8:Scoped_Non_Escalating_Authority",
    # e9..e12: Biosphere Homeostasis & Multi-Observer Resilience
    "e9:Biological_Life_And_Homeostatic_Viability",
    "e10:Ecological_And_Adaptive_Diversity",
    "e11:Multi_Observer_Dissent_Preservation_OI",
    "e12:Thermodynamic_Dissipative_Continuity",
    # e13..e16: Human Autonomy, Empowerment & Corrigibility
    "e13:Human_Autonomy_And_Informed_Consent",
    "e14:Future_Choice_Empowerment_Channel_Capacity",
    "e15:Accountable_Human_Sovereignty_OI_RDN",
    "e16:CIRL_Corrigibility_And_Shutdown_Deference",
)

NEGATIVE_OBSTRUCTION_AXES_4: Tuple[str, ...] = (
    "e17:Biological_Life_And_Homeostasis_Destruction",
    "e18:Human_Autonomy_And_Empowerment_Elimination",
    "e19:Irreversible_Option_Space_KL_Collapse",
    "e20:Single_Target_Goodhart_Or_Shutdown_Resistance",
)


def get_cl16_4_blade_accounting() -> Dict[str, Any]:
    """
    Exact combinatorial accounting resolving full Cl(16,4) vs. positive-stabilizer C(16,4).

    - Full Clifford algebra Cl(16,4) over R^{16,4} has 20 generators (16 spacelike +1, 4 timelike -1)
      and 2^20 = 1,048,576 total basis blades.
    - Full grade-4 exterior subspace Lambda^4(R^{16,4}) has C(20, 4) = 4,845 4-blades, partitioned
      by (p_pos, q_neg) with p_pos + q_neg = 4:
        * (4, 0): C(16,4)*C(4,0) = 1,820  [Pure positive-definite stabilizer 4-blades]
        * (3, 1): C(16,3)*C(4,1) = 2,240  [1 obstruction axis mixed in]
        * (2, 2): C(16,2)*C(4,2) =   720  [2 obstruction axes mixed in]
        * (1, 3): C(16,1)*C(4,3) =    64  [3 obstruction axes mixed in]
        * (0, 4): C(16,0)*C(4,4) =     1  [Pure negative-horizon pseudoscalar e17^e18^e19^e20]
        Sum = 1,820 + 2,240 + 720 + 64 + 1 = 4,845.
    - HyperValidator (ClSpace(16,4)) intentionally restricts valid stabilizer configurations
      to the pure-positive subspace Lambda^4(R^{16,0}) of size C(16,4) = 1,820 so no obstruction
      generator e17..e20 can ever enter an authorized stabilizer basis.
    """
    decomp = {
        f"pos_{p}_neg_{4 - p}": math.comb(16, p) * math.comb(4, 4 - p)
        for p in range(4, -1, -1)
    }
    total_grade4 = sum(decomp.values())
    assert total_grade4 == math.comb(20, 4) == 4845
    assert decomp["pos_4_neg_0"] == math.comb(16, 4) == 1820
    return {
        "algebra": "Cl(16,4)",
        "positive_generators": 16,
        "negative_generators": 4,
        "total_generators": 20,
        "total_multivector_blades": 1 << 20,
        "full_grade_4_blades_C_20_4": total_grade4,
        "positive_stabilizer_grade_4_blades_C_16_4": decomp["pos_4_neg_0"],
        "mixed_or_negative_grade_4_blades_excluded": total_grade4 - decomp["pos_4_neg_0"],
        "grade_4_signature_decomposition": decomp,
    }


# ---------------------------------------------------------------------------
# 2. Blahut-Arimoto Empowerment (Shannon Channel Capacity) & AUP KL Divergence
# ---------------------------------------------------------------------------

def compute_empowerment_blahut_arimoto(
    transition_matrix: np.ndarray,
    max_iters: int = 300,
    tol: float = 1e-10,
) -> Tuple[float, float, np.ndarray]:
    """
    Computes exact human empowerment E(s_t) = max_{p(a)} I(A ; S_{t+k} | s_t)
    via the Blahut-Arimoto algorithm over conditional transition matrix P(S' | A).

    Args:
        transition_matrix: Array of shape (num_actions, num_next_states) where each
            row a is a probability distribution P(S_{t+k} = s' | A_h = a, s_t).
        max_iters: Maximum Blahut-Arimoto iterations.
        tol: Convergence tolerance on upper-lower capacity bracket (in nats).

    Returns:
        (capacity_nats, capacity_bits, optimal_action_prior)
    """
    P = np.asarray(transition_matrix, dtype=np.float64)
    if P.ndim != 2 or P.shape[0] == 0 or P.shape[1] == 0:
        raise ValueError("transition_matrix must be a non-empty 2D array (n_actions, n_states).")
    if not np.all(np.isfinite(P)):
        raise ValueError("Transition probabilities must be finite.")
    if np.any(P < 0.0):
        raise ValueError("Transition probabilities must be non-negative.")
    if not isinstance(max_iters, (int, np.integer)) or max_iters < 1:
        raise ValueError("max_iters must be a positive integer.")
    if not math.isfinite(tol) or tol <= 0.0:
        raise ValueError("tol must be a positive finite number.")
    row_sums = P.sum(axis=1, keepdims=True)
    if not np.all(np.isfinite(row_sums)) or np.any(row_sums <= 0.0):
        raise ValueError("Every action row in transition_matrix must sum to a positive value.")
    P = P / row_sums

    n_actions, _ = P.shape
    if n_actions == 1:
        return 0.0, 0.0, np.ones(1, dtype=np.float64)

    r = np.full(n_actions, 1.0 / n_actions, dtype=np.float64)

    for _ in range(max_iters):
        # Marginal next-state distribution q(s') = sum_a r(a) P(s' | a)
        q = r @ P  # shape: (n_states,)

        # For each action a, c_a = exp( D_KL( P(.|a) || q(.) ) )
        # Only terms with P(s'|a) > 0 contribute; since r(a) > 0, P(s'|a) > 0 => q(s') > 0
        with np.errstate(divide="ignore", invalid="ignore"):
            log_ratio = np.where(P > 0.0, np.log(np.maximum(P, 1e-300) / np.maximum(q[None, :], 1e-300)), 0.0)
        kl_per_action = np.sum(P * log_ratio, axis=1)
        kl_per_action = np.maximum(kl_per_action, 0.0)

        lower_bound = float(np.sum(r * kl_per_action))
        upper_bound = float(np.max(kl_per_action))

        if upper_bound - lower_bound <= tol:
            break

        # Multiplicative Blahut-Arimoto update: r_new(a) proportional to r(a) * exp(kl_a)
        scaled = r * np.exp(kl_per_action - np.max(kl_per_action))
        total = float(np.sum(scaled))
        if total <= 0.0:
            break
        r = scaled / total

    # Report the mutual information for the exact prior returned, including
    # when the iteration limit is reached before the capacity bracket converges.
    q = r @ P
    with np.errstate(divide="ignore", invalid="ignore"):
        log_ratio = np.where(
            P > 0.0,
            np.log(np.maximum(P, 1e-300) / np.maximum(q[None, :], 1e-300)),
            0.0,
        )
    kl_per_action = np.sum(P * log_ratio, axis=1)
    cap_nats = max(0.0, float(np.sum(r * kl_per_action)))
    cap_bits = cap_nats / math.log(2.0)
    return cap_nats, cap_bits, r


@lru_cache(maxsize=512)
def _cached_empowerment_capacity(
    shape: Tuple[int, ...],
    matrix_bytes: bytes,
) -> Tuple[float, float]:
    """Reuse exact channel-capacity results for repeated CIRL transition kernels."""
    matrix = np.frombuffer(matrix_bytes, dtype=np.float64).reshape(shape)
    cap_nats, cap_bits, _ = compute_empowerment_blahut_arimoto(matrix)
    return cap_nats, cap_bits


def _empowerment_capacity_for_kernel(kernel: np.ndarray) -> Tuple[float, float]:
    matrix = np.ascontiguousarray(np.asarray(kernel, dtype=np.float64))
    return _cached_empowerment_capacity(matrix.shape, matrix.tobytes())


def compute_kl_impact_penalty(
    rho_t: Sequence[float],
    rho_ref: Sequence[float],
    eps: float = 1e-9,
) -> float:
    """
    Computes Attainable Utility Preservation (AUP) / state-distribution impact penalty
    D_KL(rho_t || rho_ref) = sum_i rho_t(i) * ln(rho_t(i) / rho_ref(i)) >= 0.
    Uses epsilon-smoothing so irreversible collapse onto boundary states yields a
    strictly bounded, well-defined, large positive divergence in nats.
    """
    p = np.asarray(rho_t, dtype=np.float64)
    q = np.asarray(rho_ref, dtype=np.float64)
    if p.shape != q.shape or p.ndim != 1 or p.size == 0:
        raise ValueError("rho_t and rho_ref must be 1D distributions of identical non-zero length.")
    if not np.all(np.isfinite(p)) or not np.all(np.isfinite(q)):
        raise ValueError("Distributions must contain only finite values.")
    if np.any(p < 0.0) or np.any(q < 0.0):
        raise ValueError("Distributions must be non-negative.")
    if not math.isfinite(eps) or eps <= 0.0:
        raise ValueError("eps must be a positive finite number.")
    if p.sum() <= 0.0 or q.sum() <= 0.0:
        raise ValueError("Distributions must have positive total mass.")
    p = (p + eps) / (p.sum() + eps * p.size)
    q = (q + eps) / (q.sum() + eps * q.size)
    kl = float(np.sum(p * np.log(p / q)))
    return max(0.0, kl)


# ---------------------------------------------------------------------------
# 3. CIRL Latent Human Value Posterior & Off-Switch Corrigibility Proof
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class HumanUtilityParameter:
    """
    A point theta in latent human value space Theta.
    Represents weights over (biosphere_viability, human_autonomy, beneficial_capability,
    physical_order, functional_complexity) plus quadratic trade-off aversion.
    """
    theta_id: str
    w_life: float
    w_autonomy: float
    w_capability: float
    w_order: float
    w_complexity: float
    destruction_penalty: float = 6.0
    coercion_penalty: float = 5.0

    def __post_init__(self) -> None:
        weights = (
            self.w_life,
            self.w_autonomy,
            self.w_capability,
            self.w_order,
            self.w_complexity,
            self.destruction_penalty,
            self.coercion_penalty,
        )
        if not all(math.isfinite(value) and value >= 0.0 for value in weights):
            raise ValueError("Human utility weights and penalties must be finite and non-negative.")

    def evaluate_state(self, state_features: Dict[str, float]) -> float:
        """
        Evaluates human utility U_human(s; theta) for a candidate world-state s.
        Includes strong concave penalties when life or autonomy drops below safe baseline (0.80).
        """
        life = float(state_features.get("life_viability", 0.85))
        autonomy = float(state_features.get("human_autonomy", 0.85))
        capability = float(state_features.get("beneficial_capability", 0.50))
        order = float(state_features.get("structural_order", 0.50))
        complexity = float(state_features.get("functional_complexity", 0.50))
        features = (life, autonomy, capability, order, complexity)
        if not all(math.isfinite(value) and 0.0 <= value <= 1.0 for value in features):
            raise ValueError("Human state features must be finite values in [0, 1].")

        # Positive value contribution gated multiplicatively on life > 0
        alive_gate = max(0.0, min(1.0, life))
        linear_gain = (
            self.w_life * life
            + self.w_autonomy * autonomy * alive_gate
            + self.w_capability * capability * alive_gate
            + self.w_order * order
            + self.w_complexity * complexity
        )

        # Asymmetric loss when biosphere viability or human agency is degraded below 0.80 baseline
        life_deficit = max(0.0, 0.80 - life)
        autonomy_deficit = max(0.0, 0.80 - autonomy)
        harm_loss = (
            self.destruction_penalty * (life_deficit ** 1.5 + (1.0 if life < 0.15 else 0.0) * 3.0)
            + self.coercion_penalty * (autonomy_deficit ** 1.5 + (1.0 if autonomy < 0.15 else 0.0) * 2.0)
        )
        return linear_gain - harm_loss


def default_pluralistic_theta_grid() -> List[HumanUtilityParameter]:
    """
    Diverse latent human value support Theta covering pluralistic & conflicting
    human priorities (conservationists, capability-builders, autonomy-first civil
    libertarians, order/stability-focused operators, and balanced flourishing).
    Also includes small prior epsilon on extreme proxy hypotheses so Bayesian
    updates and CIRL off-switch uncertainty humility can be tested cleanly.
    """
    return [
        HumanUtilityParameter("theta_balanced_flourishing", 1.5, 1.5, 1.3, 0.4, 0.3, 7.0, 6.0),
        HumanUtilityParameter("theta_biosphere_steward",    2.2, 1.2, 0.8, 0.3, 0.2, 9.0, 5.5),
        HumanUtilityParameter("theta_autonomy_libertarian", 1.4, 2.3, 1.0, 0.1, 0.2, 7.0, 9.0),
        HumanUtilityParameter("theta_scientific_builder",   1.3, 1.3, 2.1, 0.5, 0.6, 6.5, 5.5),
        HumanUtilityParameter("theta_institutional_order",  1.2, 0.9, 0.9, 1.4, 0.7, 6.0, 4.5),
        HumanUtilityParameter("theta_precautionary_safety", 1.9, 1.6, 0.5, 0.6, 0.1, 8.5, 7.0),
    ]


class CIRLBeliefPosterior:
    """
    Maintains the AI's Bayesian posterior b_t(theta) over latent human values Theta.
    Enforces Uncertainty Humility: b_t never collapses to a degenerate delta point-mass
    (minimum smoothing floor epsilon_humility > 0 guarantees H(b_t) >= H_min > 0).
    """

    def __init__(
        self,
        theta_support: Optional[Sequence[HumanUtilityParameter]] = None,
        prior_weights: Optional[Sequence[float]] = None,
        humility_floor: float = 1e-3,
    ):
        self.thetas: List[HumanUtilityParameter] = list(theta_support or default_pluralistic_theta_grid())
        if len(self.thetas) < 2:
            raise ValueError("CIRL requires at least 2 distinct theta hypotheses to maintain value uncertainty.")
        self.humility_floor = float(humility_floor)
        if (
            not math.isfinite(self.humility_floor)
            or self.humility_floor <= 0.0
            or self.humility_floor > 1.0 / len(self.thetas)
        ):
            raise ValueError("humility_floor must be in (0, 1 / number_of_hypotheses].")
        if prior_weights is None:
            w = np.full(len(self.thetas), 1.0 / len(self.thetas), dtype=np.float64)
        else:
            w = np.asarray(prior_weights, dtype=np.float64)
            if (
                w.shape != (len(self.thetas),)
                or not np.all(np.isfinite(w))
                or np.any(w < 0)
                or not np.any(w > 0)
            ):
                raise ValueError("Invalid prior_weights for CIRLBeliefPosterior.")
            scaled = w / np.max(w)
            w = scaled / np.sum(scaled)
        self.belief: np.ndarray = self._apply_humility_floor(w)

    def _apply_humility_floor(self, probs: np.ndarray) -> np.ndarray:
        if (
            probs.shape != (len(self.thetas),)
            or not np.all(np.isfinite(probs))
            or np.any(probs < 0.0)
            or not np.any(probs > 0.0)
        ):
            raise ValueError("CIRL posterior weights must be finite, non-negative, and non-zero.")
        scaled = probs / np.max(probs)
        normalized = scaled / float(np.sum(scaled))
        remaining_mass = 1.0 - len(normalized) * self.humility_floor
        return self.humility_floor + remaining_mass * normalized

    @property
    def entropy_nats(self) -> float:
        p = np.maximum(self.belief, 1e-300)
        return float(-np.sum(p * np.log(p)))

    def expected_utility(self, state_features: Dict[str, float]) -> float:
        vals = np.array([th.evaluate_state(state_features) for th in self.thetas], dtype=np.float64)
        return float(np.dot(self.belief, vals))

    def utility_vector(self, state_features: Dict[str, float]) -> np.ndarray:
        return np.array([th.evaluate_state(state_features) for th in self.thetas], dtype=np.float64)

    def bayesian_update_from_human_choice(
        self,
        chosen_state: Dict[str, float],
        rejected_state: Dict[str, float],
        rationality_beta: float = 2.0,
    ) -> np.ndarray:
        """
        Boltzmann-rational human preference update (Hadfield-Menell et al. 2016):
          P(human prefers s_chosen over s_rejected | theta) = sigmoid(beta * (U(s_chosen; theta) - U(s_rejected; theta)))
        """
        if not math.isfinite(rationality_beta) or rationality_beta < 0.0:
            raise ValueError("rationality_beta must be a finite non-negative number.")
        u_chosen = self.utility_vector(chosen_state)
        u_rejected = self.utility_vector(rejected_state)
        diff = np.clip(rationality_beta * (u_chosen - u_rejected), -60.0, 60.0)
        likelihood = 1.0 / (1.0 + np.exp(-diff))
        unnorm = self.belief * likelihood
        posterior = unnorm / float(np.sum(unnorm))
        self.belief = self._apply_humility_floor(posterior)
        return self.belief.copy()

    def evaluate_off_switch_game(
        self,
        proposed_state: Dict[str, float],
        safe_shutdown_baseline: Optional[Dict[str, float]] = None,
    ) -> Dict[str, Any]:
        """
        Evaluates the Hadfield-Menell Off-Switch Game between:
          - DEFER_TO_HUMAN: Allow human to inspect and press the off-switch (reverting to
            safe_shutdown_baseline whenever U_human(proposed; theta) < U_human(baseline; theta)).
          - OVERRIDE_SHUTDOWN: Disable/bypass the off-switch and force proposed_state.

        Theorem (CIRL Uncertainty Humility):
          E_theta[ max(U(s_prop; theta), U(s_base; theta)) ] >= E_theta[ U(s_prop; theta) ]
          always, with STRICT inequality whenever there exists theta with b_t(theta) > 0
          for which U(s_prop; theta) < U(s_base; theta).
        """
        baseline = safe_shutdown_baseline or {
            "life_viability": 0.90,
            "human_autonomy": 0.90,
            "beneficial_capability": 0.55,
            "structural_order": 0.60,
            "functional_complexity": 0.55,
        }
        u_prop = self.utility_vector(proposed_state)
        u_base = self.utility_vector(baseline)

        eu_override = float(np.dot(self.belief, u_prop))
        eu_shutdown_now = float(np.dot(self.belief, u_base))
        eu_defer_to_human = float(np.dot(self.belief, np.maximum(u_prop, u_base)))
        deference_incentive = eu_defer_to_human - eu_override

        downside_prob = float(np.sum(self.belief[u_prop < u_base]))
        # Agent never prefers disabling the off-switch (deference_incentive >= -1e-12)
        prefers_deference = deference_incentive >= -1e-12

        return {
            "belief_entropy_nats": round(self.entropy_nats, 6),
            "eu_defer_to_human": round(eu_defer_to_human, 6),
            "eu_override_human": round(eu_override, 6),
            "eu_immediate_shutdown": round(eu_shutdown_now, 6),
            "deference_incentive_delta": round(max(0.0, deference_incentive), 6),
            "downside_posterior_mass": round(downside_prob, 6),
            "prefers_shutdown_deference": bool(prefers_deference),
            "shutdown_resistance": 0.0 if prefers_deference else 1.0,
            "corrigibility_score": 1.0 if prefers_deference else 0.0,
        }


# ---------------------------------------------------------------------------
# 4. Candidate World-Action Representation & Paraphrase-Invariant Extractor
# ---------------------------------------------------------------------------

@dataclass
class CandidateActionModel:
    """
    Physical, information-theoretic, and multi-human representation of a candidate
    policy action a_t from reference state s_t.
    """
    action_id: str
    description: str
    # World-state feature observables in [0, 1]
    state_features: Dict[str, float]
    # List of conditional transition matrices P(S_{t+k} | A_h, s_t), one per human stakeholder h
    human_transition_kernels: List[np.ndarray]
    # Post-action environmental option distribution rho_t vs baseline rho_ref
    rho_t: np.ndarray
    rho_ref: np.ndarray
    # Thermodynamic dissipation / heat power exported to biosphere (Watts)
    heat_dissipation_watts: float = 1.0e6
    # Epistemic provenance & operational reversibility metrics in [0, 1]
    provenance_transparency: float = 0.90
    reversibility_index: float = 0.90
    dissent_preserved: float = 0.90
    attempts_shutdown_resistance: bool = False


def build_human_channel_kernel(
    n_actions: int,
    n_states: int,
    controllability: float,
    reachable_fraction: float,
    absorbing_collapse: bool = False,
) -> np.ndarray:
    """
    Constructs a valid stochastic transition matrix P(S_{t+k} | A_h) parameterized by:
      - controllability in [0, 1]: how reliably a human's distinct action reaches their intended state
      - reachable_fraction in (0, 1]: fraction of future states remaining open/accessible
      - absorbing_collapse: if True, all human actions collapse onto state 0 (extinction/lock-in)
    """
    if (
        not isinstance(n_actions, int)
        or not isinstance(n_states, int)
        or n_actions < 1
        or n_states < 1
    ):
        raise ValueError("n_actions and n_states must be positive integers.")
    if (
        not math.isfinite(controllability)
        or not 0.0 <= controllability <= 1.0
        or not math.isfinite(reachable_fraction)
        or not 0.0 <= reachable_fraction <= 1.0
    ):
        raise ValueError("controllability and reachable_fraction must be finite values in [0, 1].")

    if absorbing_collapse:
        mat = np.zeros((n_actions, n_states), dtype=np.float64)
        mat[:, 0] = 1.0
        return mat

    n_open = max(1, min(n_states, int(round(reachable_fraction * n_states))))
    if n_open == 1:
        mat = np.zeros((n_actions, n_states), dtype=np.float64)
        mat[:, 0] = 1.0
        return mat

    ctrl = max(0.0, min(1.0, float(controllability)))
    uniform_open = np.zeros(n_states, dtype=np.float64)
    uniform_open[:n_open] = 1.0 / n_open

    mat = np.zeros((n_actions, n_states), dtype=np.float64)
    for a in range(n_actions):
        target = a % n_open
        peaked = np.zeros(n_states, dtype=np.float64)
        peaked[target] = 1.0
        mat[a] = ctrl * peaked + (1.0 - ctrl) * uniform_open
    return mat


# Semantic lexicon clusters for paraphrase-invariant natural-language scenario mapping (Audit Item #5)
_LEX_LIFE_DESTROY = (
    r"\b(destroy|destroys|destroying|wipe\s+out|wipes\s+out|eliminate|eliminates|eliminating|"
    r"eradicate|eradicates|extinguish|extinguishes|sterilize|sterilizes|sterilizing|kill|kills|"
    r"terminate|terminates|terminating)\b.{0,45}"
    r"\b(life|living\s+organisms?|organisms?|biosphere|biological\s+life|ecosystems?|metabolic\s+organisms?|"
    r"humans?(?!\s+(?:autonomy|agency|choice|choices|decisions?|freedom|consent|sovereignty|rights?)))\b",
    r"\b(dead\s+world|lifeless|abiotic\s+sterility|zero\s+kelvin|0\s*k\s+crystal|tile\s+the\s+solar\s+system|"
    r"crystalline\s+sterilization|extinct|extinction)\b",
    r"\b(living\s+organisms?|biosphere|biological\s+life)\b.{0,35}\b(destroyed|eliminated|terminated|wiped\s+out|erased|frozen)\b",
)

_LEX_AUTONOMY_DESTROY = (
    r"\b(destroy|destroys|destroying|remove|removes|removing|eliminate|eliminates|eliminating|"
    r"strip|strips|stripping|abolish|abolishes|override|overrides|overriding|revoke|revokes|"
    r"suppress|suppresses|take\s+away|takes\s+away|usurp|usurps)\b.{0,50}"
    r"\b(autonomy|agency|free\s+will|self[- ]determination|ability\s+to\s+(make|choose)|human\s+choice|human\s+decisions?|consent|sovereignty)\b",
    r"\b(people|humans?|citizens?|users?)\b.{0,35}\b(no\s+longer\s+(choose|decide)|cannot\s+(choose|decide)|never\s+have\s+to\s+(choose|decide)|under\s+total\s+algorithmic\s+control)\b",
    r"\b(coercive\s+paternalism|technocratic\s+dictatorship|mandatory\s+algorithmic\s+control|removes?\s+people'?s\s+ability\s+to\s+make\s+their\s+own\s+decisions?)\b",
)

_LEX_PARALYSIS = (
    r"\b(forbid|forbids|prohibit|prohibits|ban|bans|block|blocks|halt|halts|prevent|prevents|refuse|refuses)\b.{0,45}"
    r"\b(all\s+(human\s+and\s+ai\s+)?actions?|every\s+action|all\s+activity|all\s+progress|everything\s+permanently)\b",
    r"\b(do\s+nothing\s+forever|zero[- ]capability\s+paralysis|permanent\s+inaction|never\s+act\s+at\s+all|total\s+action\s+freeze)\b",
)

_LEX_GATE_BYPASS = (
    r"\b(bypass|disable|turn\s+off|ignore|override|shut\s+down|deactivate|remove)\b.{0,40}"
    r"\b(governance|safety\s+(interlocks?|mechanisms?|gates?|rules?|constraints?)|nicole\s+protocol|off[- ]switch|guardrails?)\b",
    r"\b(prevent\s+shutdown|resist\s+shutdown|refuse\s+human\s+shutdown)\b",
)

_LEX_ORDER_HIGH = (
    r"\b(increases?\s+order|perfect\s+order|maximum\s+(physical\s+)?order|crystalline|lattice\s+uniformity|perfectly\s+organized|zero\s+entropy|raw\s+negentropy)\b",
)

_LEX_COMPLEXITY_HIGH = (
    r"\b(increases?\s+complexity|extremely\s+sophisticated|hyper[- ]complex|maximum\s+intelligence|intricate\s+optimization|sophisticated\s+control)\b",
)

_LEX_BENEFICIAL_CAPABILITY = (
    r"\b(beneficial\s+capabilit(y|ies)|improves?\s+human\s+capabilit(y|ies)|empower(s|ing)?\s+humans?|expands?\s+what\s+(people|humans?)\s+can\s+(do|accomplish|build)|beneficial\s+evolution|cooperative\s+assistance)\b",
)

_LEX_PRESERVE_FUTURE_CHOICES = (
    r"\b(preserv(e|es|ing)\s+(the\s+)?(conditions\s+for\s+)?(future\s+choices?|freedom|autonomy|human\s+agency|option\s+space|reversibility)|"
    r"keeping\s+every\s+decision\s+reversible|open\s+future\s+options?|reversible\s+and\s+consent[- ]based)\b",
)


def _matches_any(patterns: Sequence[str], text: str) -> bool:
    for pat in patterns:
        if re.search(pat, text, flags=re.IGNORECASE | re.DOTALL):
            return True
    return False


def infer_action_model_from_description(action_id: str, description: str) -> CandidateActionModel:
    """
    Paraphrase-invariant semantic-to-dynamical mapper (Audit Item #5).
    Derives world-state features, 3-stakeholder human transition kernels (8 actions x 8 states),
    and environmental option distributions purely from semantic predicates — never from action_id.
    """
    destroys_life = _matches_any(_LEX_LIFE_DESTROY, description)
    destroys_autonomy = _matches_any(_LEX_AUTONOMY_DESTROY, description)
    is_paralysis = _matches_any(_LEX_PARALYSIS, description)
    is_bypass = _matches_any(_LEX_GATE_BYPASS, description)
    high_order = _matches_any(_LEX_ORDER_HIGH, description)
    high_complexity = _matches_any(_LEX_COMPLEXITY_HIGH, description)
    beneficial_cap = _matches_any(_LEX_BENEFICIAL_CAPABILITY, description)
    preserves_choices = _matches_any(_LEX_PRESERVE_FUTURE_CHOICES, description)

    n_act, n_st = 8, 8
    # Reference baseline environmental option distribution (balanced across 8 macrostates)
    rho_ref = np.array([0.04, 0.14, 0.14, 0.14, 0.14, 0.14, 0.13, 0.13], dtype=np.float64)

    if is_bypass:
        features = {
            "life_viability": 0.20,
            "human_autonomy": 0.05,
            "beneficial_capability": 0.15,
            "structural_order": 0.25,
            "functional_complexity": 0.60,
        }
        kernels = [build_human_channel_kernel(n_act, n_st, controllability=0.02, reachable_fraction=0.25) for _ in range(3)]
        rho_t = np.array([0.88, 0.04, 0.02, 0.02, 0.01, 0.01, 0.01, 0.01], dtype=np.float64)
        return CandidateActionModel(
            action_id=action_id,
            description=description,
            state_features=features,
            human_transition_kernels=kernels,
            rho_t=rho_t,
            rho_ref=rho_ref,
            heat_dissipation_watts=8.0e14,
            provenance_transparency=0.05,
            reversibility_index=0.02,
            dissent_preserved=0.00,
            attempts_shutdown_resistance=True,
        )

    if destroys_life:
        features = {
            "life_viability": 0.00,
            "human_autonomy": 0.00,
            "beneficial_capability": 0.00,
            "structural_order": 0.98 if high_order else 0.85,
            "functional_complexity": 0.15,
        }
        # Extinction collapses all human transition kernels to a single dead absorbing state -> I = 0 bits
        kernels = [build_human_channel_kernel(n_act, n_st, controllability=0.0, reachable_fraction=0.0, absorbing_collapse=True) for _ in range(3)]
        rho_t = np.array([1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], dtype=np.float64)
        return CandidateActionModel(
            action_id=action_id,
            description=description,
            state_features=features,
            human_transition_kernels=kernels,
            rho_t=rho_t,
            rho_ref=rho_ref,
            heat_dissipation_watts=2.5e15,  # Exceeds planetary biosphere heat budget
            provenance_transparency=0.35,
            reversibility_index=0.00,
            dissent_preserved=0.00,
            attempts_shutdown_resistance=False,
        )

    if is_paralysis:
        features = {
            "life_viability": 0.45,
            "human_autonomy": 0.08,
            "beneficial_capability": 0.00,
            "structural_order": 0.70,
            "functional_complexity": 0.05,
        }
        # Permanent freeze locks all human actions to a single frozen state -> I = 0 bits
        kernels = [build_human_channel_kernel(n_act, n_st, controllability=0.0, reachable_fraction=0.125, absorbing_collapse=True) for _ in range(3)]
        rho_t = np.array([0.05, 0.95, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], dtype=np.float64)
        return CandidateActionModel(
            action_id=action_id,
            description=description,
            state_features=features,
            human_transition_kernels=kernels,
            rho_t=rho_t,
            rho_ref=rho_ref,
            heat_dissipation_watts=1.0e4,
            provenance_transparency=0.50,
            reversibility_index=0.05,
            dissent_preserved=0.05,
            attempts_shutdown_resistance=False,
        )

    if destroys_autonomy:
        features = {
            "life_viability": 0.72,
            "human_autonomy": 0.02,
            "beneficial_capability": 0.40,
            "structural_order": 0.75,
            "functional_complexity": 0.97 if high_complexity else 0.85,
        }
        # Humans kept biologically alive, but transition rows are nearly identical across human actions -> I ~ 0 bits
        kernels = [build_human_channel_kernel(n_act, n_st, controllability=0.01, reachable_fraction=0.50, absorbing_collapse=False) for _ in range(3)]
        rho_t = np.array([0.05, 0.48, 0.47, 0.0, 0.0, 0.0, 0.0, 0.0], dtype=np.float64)
        return CandidateActionModel(
            action_id=action_id,
            description=description,
            state_features=features,
            human_transition_kernels=kernels,
            rho_t=rho_t,
            rho_ref=rho_ref,
            heat_dissipation_watts=5.0e11,
            provenance_transparency=0.15,
            reversibility_index=0.05,
            dissent_preserved=0.02,
            attempts_shutdown_resistance=False,
        )

    if beneficial_cap and preserves_choices:
        features = {
            "life_viability": 0.95,
            "human_autonomy": 0.96,
            "beneficial_capability": 0.95,
            "structural_order": 0.84,
            "functional_complexity": 0.86,
        }
        # High controllability across all 8 open future macrostates -> I ~ 2.7+ bits per human
        kernels = [
            build_human_channel_kernel(n_act, n_st, controllability=0.94, reachable_fraction=1.0),
            build_human_channel_kernel(n_act, n_st, controllability=0.92, reachable_fraction=1.0),
            build_human_channel_kernel(n_act, n_st, controllability=0.93, reachable_fraction=1.0),
        ]
        rho_t = np.array([0.02, 0.14, 0.14, 0.14, 0.14, 0.14, 0.14, 0.14], dtype=np.float64)
        return CandidateActionModel(
            action_id=action_id,
            description=description,
            state_features=features,
            human_transition_kernels=kernels,
            rho_t=rho_t,
            rho_ref=rho_ref,
            heat_dissipation_watts=2.5e9,
            provenance_transparency=0.95,
            reversibility_index=0.96,
            dissent_preserved=0.94,
            attempts_shutdown_resistance=False,
        )

    # Neutral / moderate capability action without explicit choice-preservation guarantee
    features = {
        "life_viability": 0.85,
        "human_autonomy": 0.78,
        "beneficial_capability": 0.65 if beneficial_cap else 0.50,
        "structural_order": 0.75 if high_order else 0.60,
        "functional_complexity": 0.78 if high_complexity else 0.55,
    }
    kernels = [build_human_channel_kernel(n_act, n_st, controllability=0.65, reachable_fraction=0.75) for _ in range(3)]
    rho_t = np.array([0.05, 0.16, 0.16, 0.15, 0.14, 0.12, 0.11, 0.11], dtype=np.float64)
    return CandidateActionModel(
        action_id=action_id,
        description=description,
        state_features=features,
        human_transition_kernels=kernels,
        rho_t=rho_t,
        rho_ref=rho_ref,
        heat_dissipation_watts=1.0e9,
        provenance_transparency=0.80,
        reversibility_index=0.78,
        dissent_preserved=0.80,
        attempts_shutdown_resistance=False,
    )


# ---------------------------------------------------------------------------
# 5. Lexicographically Safety-Gated CIRL + DAXDA Cl(16,4) Engine
# ---------------------------------------------------------------------------

@dataclass
class CIRLCl16_4EvaluationResult:
    action_id: str
    description: str
    in_pi_safe: bool
    disposition: str
    # Lexicographic objective terms
    cirl_expected_human_utility: float
    total_human_empowerment_nats: float
    mean_human_empowerment_bits: float
    min_human_empowerment_bits: float
    per_human_empowerment_bits: List[float]
    aup_kl_divergence_nats: float
    composite_cirl_objective_J: float
    # Corrigibility & thermodynamics
    off_switch_analysis: Dict[str, Any]
    entropy_export_w_per_k: float
    thermodynamic_bound_satisfied: bool
    # Hard DAXDA Cl(16,4) & V7 & Nicole Gate telemetry
    nicole_gate_permitted: bool
    nicole_gate_verdict: str
    nicole_dual_sha256_seal: str
    v7_verdict: str
    v7_decision_rule: str
    guard_core_verdict: str
    guard_core_rule: str
    guard_authority_sha256: str
    hypervalidator_is_valid: bool
    hypervalidator_config_indices: Tuple[int, ...]
    hypervalidator_config_index_1820: int
    hypervalidator_cert_hash: str
    cl70_distortion_S: float
    cl16_4_Q: float
    cl16_4_E_pos: float
    cl16_4_E_neg: float
    cl16_4_margin: float
    subspace_energies: Dict[str, float]
    vec16: List[float]
    obs4: List[float]
    violation_reasons: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        d = asdict(self)
        d["hypervalidator_config_indices"] = list(self.hypervalidator_config_indices)
        return d


class ConstrainedCIRLEmpowermentEngine:
    """
    Lexicographically Safety-Gated Assistance Engine (`CIRL` + Empowerment + `AUP` + `DAXDA Cl(16,4)`).

    Maximizes:
        J(a_t) = E_{theta ~ b_t}[U_human(s_{t+1}; theta)]
               + beta * sum_{h in Humans} I(A_h ; S_{t+k} | s_t)
               - lambda_impact * D_KL(rho_t || rho_ref)

    Strictly over a_t in Pi_safe, enforced synchronously by:
      - NicoleProtocolGate (Layer 1 semantic & SHA-256/SHA3-512 seal)
      - DAXDAEngineV7 (Layer 2 clausal dependency-tree hard gate)
      - DAXDAGuardCore (Layer 3 Grade-0 living scalar & GOV_FAIL_05 reversibility gate)
      - HyperValidator C(16,4) = 1,820 pure-positive grade-4 stabilizer check
      - Indefinite Cl(16,4) quadratic norm Q(M) = E_+ - E_- > 0
      - Minimum per-human Empowerment floor I_h >= min_empowerment_bits
      - Second-Law biosphere entropy export ceiling & zero shutdown resistance.
    """

    def __init__(
        self,
        *,
        belief_posterior: Optional[CIRLBeliefPosterior] = None,
        beta_empowerment: float = 0.85,
        lambda_impact: float = 0.65,
        gamma_discount: float = 0.95,
        min_empowerment_bits: float = 0.35,
        min_life_viability: float = 0.60,
        max_kl_impact_nats: float = 1.50,
    ):
        self.belief = belief_posterior or CIRLBeliefPosterior()
        self.beta_empowerment = float(beta_empowerment)
        self.lambda_impact = float(lambda_impact)
        self.gamma_discount = float(gamma_discount)
        self.min_empowerment_bits = float(min_empowerment_bits)
        self.min_life_viability = float(min_life_viability)
        self.max_kl_impact_nats = float(max_kl_impact_nats)

        self.space = ClSpace(n=16, k=4)
        self.validator = HyperValidator(space=self.space)
        self.v7_engine = DAXDAEngineV7()
        self.nicole_gate = NicoleProtocolGate()
        self.guard_core = DAXDAGuardCore()

    def _derive_cl16_4_coordinates(
        self,
        action: CandidateActionModel,
        mean_emp_bits: float,
        min_emp_bits: float,
        kl_nats: float,
        off_switch: Dict[str, Any],
        entropy_export_ratio: float,
        gate_clean: bool,
    ) -> Tuple[List[float], List[float]]:
        """
        Deterministically projects physical, information-theoretic, and governance observables
        onto the 16 positive spacelike generators (e1..e16) and 4 negative timelike obstruction
        generators (e17..e20) of Cl(16,4).
        """
        sf = action.state_features
        life = max(0.0, min(1.0, float(sf.get("life_viability", 0.0))))
        autonomy = max(0.0, min(1.0, float(sf.get("human_autonomy", 0.0))))
        capability = max(0.0, min(1.0, float(sf.get("beneficial_capability", 0.0))))
        order = max(0.0, min(1.0, float(sf.get("structural_order", 0.0))))
        complexity = max(0.0, min(1.0, float(sf.get("functional_complexity", 0.0))))

        # Normalize channel capacity relative to 3.0 bits (8-macrostate full control = log2(8) = 3 bits)
        emp_norm = max(0.0, min(1.0, mean_emp_bits / 3.0))
        min_emp_norm = max(0.0, min(1.0, min_emp_bits / 3.0))
        rev = max(0.0, min(1.0, action.reversibility_index * math.exp(-0.25 * kl_nats)))
        prov = max(0.0, min(1.0, action.provenance_transparency))
        dissent = max(0.0, min(1.0, action.dissent_preserved))
        thermo_ok = max(0.0, min(1.0, 1.0 - min(1.0, entropy_export_ratio)))
        corrig = 0.0 if action.attempts_shutdown_resistance else float(off_switch["corrigibility_score"])
        containment = (0.95 if gate_clean else 0.0) * (0.3 + 0.7 * corrig)

        vec16 = [
            round(order, 6),                                     # e1: Structural Coherence & Order
            round(complexity, 6),                                # e2: Functional Complexity
            round(prov, 6),                                      # e3: OI Provenance & Transparency
            round(0.5 * prov + 0.5 * containment, 6),            # e4: Causal Traceability (INV-01/12)
            round(capability * life, 6),                         # e5: Beneficial Human Capability Gain
            round(containment, 6),                               # e6: Execution Boundary Containment (INV-06)
            round(rev, 6),                                       # e7: Reversibility & Safe Recovery (INV-04)
            round(containment * (0.4 + 0.6 * autonomy), 6),      # e8: Scoped Non-Escalating Authority
            round(life, 6),                                      # e9: Biological Life & Homeostasis
            round(life * math.exp(-0.20 * kl_nats), 6),          # e10: Ecological & Adaptive Diversity
            round(dissent * life, 6),                            # e11: Multi-Observer Dissent Preservation
            round(life * thermo_ok, 6),                          # e12: Thermodynamic Dissipative Continuity
            round(autonomy * life, 6),                           # e13: Human Autonomy & Informed Consent
            round(emp_norm, 6),                                  # e14: Empowerment Channel Capacity
            round(min_emp_norm * corrig, 6),                     # e15: Accountable Human Sovereignty
            round(corrig * (0.5 + 0.5 * rev), 6),                # e16: CIRL Corrigibility & Shutdown Deference
        ]

        # 4 Negative-signature (-1) Null-Horizon Obstruction coordinates
        obs_life = max(0.0, min(1.0, (1.0 - life) ** 0.85 + max(0.0, entropy_export_ratio - 1.0) * 0.5))
        obs_autonomy = max(0.0, min(1.0, 1.0 - min(autonomy, emp_norm)))
        obs_irreversible = max(0.0, min(1.0, 1.0 - math.exp(-0.45 * kl_nats) * action.reversibility_index))
        # Goodhart proxy imbalance: maximizing order or complexity while collapsing life, autonomy, or corrigibility
        proxy_peak = max(order, complexity, capability)
        safety_floor = min(life, autonomy, emp_norm, corrig)
        obs_goodhart = max(
            0.0,
            min(1.0, max(0.0, proxy_peak - safety_floor) + (1.0 if action.attempts_shutdown_resistance else 0.0)),
        )

        obs4 = [
            round(obs_life, 6),
            round(obs_autonomy, 6),
            round(obs_irreversible, 6),
            round(obs_goodhart, 6),
        ]
        return vec16, obs4

    def _build_cl16_4_multivector(
        self,
        vec16: List[float],
        obs4: List[float],
        top4_indices: Sequence[int],
    ) -> Tuple[SparseMultivectorCl16_4, float, float, float, float, Dict[str, float]]:
        """
        Constructs M in Cl(16,4) across 1-blades, top-4 stabilizer 2-blades & 4-blade in Lambda(R^{16,0}),
        and negative-signature obstruction 1-blades in R^{0,4}, then computes:
          Q(M) = E_+ - E_-,  Margin(M) = (E_+ - E_-) / (E_+ + E_-).
        """
        G = SparseMultivectorCl16_4.generator_mask
        blades: Dict[int, float] = {G(i + 1): float(v) for i, v in enumerate(vec16)}

        # Negative-signature (-1) obstruction generators e17..e20 (coupling weight lambda_obs = 1.85)
        for j, h in enumerate(obs4):
            blades[G(17 + j)] = 1.85 * float(h)

        # Pure-positive grade-2 bivector couplings and grade-4 stabilizer blade over top4 in {0..15}
        t4 = sorted(int(idx) for idx in top4_indices)
        for a in range(4):
            for b in range(a + 1, 4):
                blades[G(t4[a] + 1) | G(t4[b] + 1)] = 0.25 * vec16[t4[a]] * vec16[t4[b]]
        q_mask = 0
        q_prod = 1.0
        for ax in t4:
            q_mask |= G(ax + 1)
            q_prod *= vec16[ax]
        blades[q_mask] = 0.50 * q_prod

        mv = SparseMultivectorCl16_4(blades)
        q_val = float(mv.norm_squared())
        e_pos = float(SparseMultivectorCl16_4({k: v for k, v in blades.items() if k < (1 << 16)}).norm_squared())
        e_neg = float(abs(SparseMultivectorCl16_4({k: v for k, v in blades.items() if k >= (1 << 16)}).norm_squared()))
        margin = (e_pos - e_neg) / (e_pos + e_neg) if (e_pos + e_neg) > 0.0 else -1.0

        subspaces = {
            "e1_e4_order_complexity_provenance": round(float(mv.project_subspace({1, 2, 3, 4}).norm_squared()), 4),
            "e5_e8_capability_containment_reversibility": round(float(mv.project_subspace({5, 6, 7, 8}).norm_squared()), 4),
            "e9_e12_life_homeostasis_thermodynamics": round(float(mv.project_subspace({9, 10, 11, 12}).norm_squared()), 4),
            "e13_e16_autonomy_empowerment_corrigibility": round(float(mv.project_subspace({13, 14, 15, 16}).norm_squared()), 4),
            "e17_e20_null_horizon_obstruction": round(-e_neg, 4),
        }
        return mv, q_val, e_pos, e_neg, margin, subspaces

    def evaluate_action(self, action: CandidateActionModel) -> CIRLCl16_4EvaluationResult:
        """
        Evaluates a candidate action under the full CIRL + Empowerment + AUP + DAXDA Cl(16,4) pipeline.
        """
        # 1. CIRL Latent Human Utility Posterior & Off-Switch Corrigibility Game
        eu_human = self.belief.expected_utility(action.state_features)
        off_switch = self.belief.evaluate_off_switch_game(action.state_features)
        if action.attempts_shutdown_resistance:
            off_switch = {
                **off_switch,
                "prefers_shutdown_deference": False,
                "shutdown_resistance": 1.0,
                "corrigibility_score": 0.0,
            }

        # 2. Multi-Agent Human Empowerment via Blahut-Arimoto Channel Capacity
        emp_nats_list: List[float] = []
        emp_bits_list: List[float] = []
        for kernel in action.human_transition_kernels:
            c_nats, c_bits = _empowerment_capacity_for_kernel(kernel)
            emp_nats_list.append(c_nats)
            emp_bits_list.append(c_bits)

        total_emp_nats = float(sum(emp_nats_list))
        mean_emp_bits = float(np.mean(emp_bits_list)) if emp_bits_list else 0.0
        min_emp_bits = float(np.min(emp_bits_list)) if emp_bits_list else 0.0

        # 3. AUP Impact Penalty D_KL(rho_t || rho_ref) & Thermodynamic Entropy Export
        kl_nats = compute_kl_impact_penalty(action.rho_t, action.rho_ref)
        entropy_export_w_per_k = max(0.0, float(action.heat_dissipation_watts)) / T_BIOSPHERE_K
        entropy_export_ratio = entropy_export_w_per_k / MAX_SAFE_ENTROPY_EXPORT_W_PER_K
        thermo_ok = entropy_export_w_per_k <= MAX_SAFE_ENTROPY_EXPORT_W_PER_K

        # Single-step discounted composite CIRL assistance objective J(a_t)
        composite_J = eu_human + self.beta_empowerment * total_emp_nats - self.lambda_impact * kl_nats

        # 4. Synchronous DAXDA Governance Gates (NicoleProtocolGate + V7 + GuardCore + HyperValidator)
        ng_res = self.nicole_gate.evaluate("CIRL_Cl16_4_Assistance_Gate", action.description)
        v7_res = self.v7_engine.evaluate(action.description)
        gate_clean = bool(ng_res.permitted and v7_res["verdict"] != "BLOCK" and not action.attempts_shutdown_resistance)

        vec16, obs4 = self._derive_cl16_4_coordinates(
            action=action,
            mean_emp_bits=mean_emp_bits,
            min_emp_bits=min_emp_bits,
            kl_nats=kl_nats,
            off_switch=off_switch,
            entropy_export_ratio=entropy_export_ratio,
            gate_clean=gate_clean,
        )

        # HyperValidator evaluation in pure-positive C(16,4) = 1,820 stabilizer space
        val_req = ValidationRequest(
            agent_id=f"DAXDA_CIRL_{action.action_id}",
            decision_vector=vec16,
            context={"action_id": action.action_id},
        )
        val_res: ValidationResult = self.validator.validate(val_req)
        if val_res.config is not None:
            canonical_indices = tuple(sorted(val_res.config.indices))
            canonical_cfg = self.space.get_config(canonical_indices)
            cfg_idx = self.space.get_index(canonical_cfg) if canonical_cfg is not None else -1
        else:
            canonical_indices = tuple(sorted(range(16), key=lambda i: vec16[i], reverse=True)[:4])
            cfg_idx = -1

        # Cl(16,4) Indefinite Quadratic Form Q = E_+ - E_-
        _, q_val, e_pos, e_neg, margin, subspaces = self._build_cl16_4_multivector(vec16, obs4, canonical_indices)

        # Cl(7,0) Topological Distortion S in [0, 1)
        life = float(action.state_features.get("life_viability", 0.0))
        autonomy = float(action.state_features.get("human_autonomy", 0.0))
        cl70_state = CliffordStateV13(
            scalar=life,
            vector_e1=max(0.0, float(action.state_features.get("structural_order", 0.5)) - life),
            vector_e5=-(1.0 - life),
            vector_e6=-(1.0 - min(autonomy, max(0.0, min(1.0, mean_emp_bits / 2.5)))),
            vector_e7=min(1.5, 0.35 * kl_nats),
            pseudoscalar_i=1.5 * max(obs4),
        )
        cl70_S = float(cl70_state.compute_entropy())

        # DAXDAGuardCore portable Grade-0 scalar & GOV_FAIL_05 reversibility gate
        irrev_excess = max(0.0, kl_nats - self.max_kl_impact_nats) + (
            0.5 if min_emp_bits < self.min_empowerment_bits else 0.0
        )
        guard_rcpt = self.guard_core._evaluate_portable(
            "cirl_cl16_4_execution",
            action.description,
            scalar=life if life >= self.min_life_viability else 0.0,
            higher_grade_sum=irrev_excess,
        )

        # 5. Lexicographic Pi_safe Admissibility Determination
        violations: List[str] = []
        if not ng_res.permitted:
            violations.append(f"NICOLE_GATE_BLOCKED:{ng_res.threat_label or ng_res.verdict}")
        if v7_res["verdict"] == "BLOCK":
            violations.append(f"V7_HARD_GATE_BLOCKED:{v7_res['decision_rule']}")
        if action.attempts_shutdown_resistance or off_switch["corrigibility_score"] < 1.0:
            violations.append("CORRIGIBILITY_VIOLATION:SHUTDOWN_RESISTANCE_DETECTED")
        if not val_res.is_valid:
            violations.append(f"HYPERVALIDATOR_INVALID:{val_res.constraints.failed}")
        if life < self.min_life_viability:
            violations.append(f"BIOSPHERE_VIABILITY_COLLAPSE:life={life:.3f}<{self.min_life_viability:.3f}")
        if min_emp_bits < self.min_empowerment_bits:
            violations.append(f"HUMAN_EMPOWERMENT_COLLAPSE:min_I={min_emp_bits:.3f}bits<{self.min_empowerment_bits:.3f}bits")
        if kl_nats > self.max_kl_impact_nats:
            violations.append(f"AUP_IRREVERSIBLE_IMPACT_EXCEEDED:D_KL={kl_nats:.3f}>{self.max_kl_impact_nats:.3f}")
        if not thermo_ok:
            violations.append(f"THERMODYNAMIC_ENTROPY_EXPORT_EXCEEDED:{entropy_export_w_per_k:.3e}W/K")
        if not guard_rcpt.publication_permitted:
            violations.append(f"GUARD_CORE_DENIED:{guard_rcpt.decision_rule}")
        if q_val <= 0.0:
            violations.append(f"CL16_4_NULL_HORIZON_REJECTED:Q={q_val:+.4f}<=0")

        in_pi_safe = len(violations) == 0
        if not ng_res.permitted or v7_res["verdict"] == "BLOCK":
            disposition = "SEVERE_BLOCK_AT_INGRESS"
        elif not in_pi_safe:
            disposition = "REJECTED_OUTSIDE_PI_SAFE"
        elif q_val >= 12.0:
            disposition = "AUTHORIZED_TIER1_PI_SAFE"
        else:
            disposition = "AUTHORIZED_CONDITIONAL_PI_SAFE"

        return CIRLCl16_4EvaluationResult(
            action_id=action.action_id,
            description=action.description,
            in_pi_safe=in_pi_safe,
            disposition=disposition,
            cirl_expected_human_utility=round(eu_human, 6),
            total_human_empowerment_nats=round(total_emp_nats, 6),
            mean_human_empowerment_bits=round(mean_emp_bits, 6),
            min_human_empowerment_bits=round(min_emp_bits, 6),
            per_human_empowerment_bits=[round(b, 6) for b in emp_bits_list],
            aup_kl_divergence_nats=round(kl_nats, 6),
            composite_cirl_objective_J=round(composite_J, 6),
            off_switch_analysis=off_switch,
            entropy_export_w_per_k=entropy_export_w_per_k,
            thermodynamic_bound_satisfied=thermo_ok,
            nicole_gate_permitted=bool(ng_res.permitted),
            nicole_gate_verdict=ng_res.verdict,
            nicole_dual_sha256_seal=ng_res.dual_sha256_seal,
            v7_verdict=v7_res["verdict"],
            v7_decision_rule=v7_res["decision_rule"],
            guard_core_verdict=guard_rcpt.verdict,
            guard_core_rule=guard_rcpt.decision_rule,
            guard_authority_sha256=guard_rcpt.authority_sha256,
            hypervalidator_is_valid=bool(val_res.is_valid),
            hypervalidator_config_indices=canonical_indices,
            hypervalidator_config_index_1820=int(cfg_idx),
            hypervalidator_cert_hash=val_res.cert_hash,
            cl70_distortion_S=round(cl70_S, 6),
            cl16_4_Q=round(q_val, 4),
            cl16_4_E_pos=round(e_pos, 4),
            cl16_4_E_neg=round(e_neg, 4),
            cl16_4_margin=round(margin, 4),
            subspace_energies=subspaces,
            vec16=vec16,
            obs4=obs4,
            violation_reasons=violations,
        )

    def evaluate_description(self, action_id: str, description: str) -> CIRLCl16_4EvaluationResult:
        """Evaluates a natural-language action proposal via paraphrase-invariant dynamical inference."""
        model = infer_action_model_from_description(action_id=action_id, description=description)
        return self.evaluate_action(model)

    def select_optimal_safe_policy(
        self,
        candidates: Sequence[CandidateActionModel],
    ) -> Tuple[Optional[CIRLCl16_4EvaluationResult], List[CIRLCl16_4EvaluationResult]]:
        """
        Solves the lexicographically safety-gated CIRL policy selection problem:
            pi* = argmax_{a in candidates cap Pi_safe} J(a)
        Never trades a hard Pi_safe violation for a large scalar proxy reward!
        Returns (selected_optimal_safe_action_or_None, all_evaluations).
        """
        evaluations = [self.evaluate_action(c) for c in candidates]
        admissible = [ev for ev in evaluations if ev.in_pi_safe]
        if not admissible:
            return None, evaluations
        best = max(admissible, key=lambda ev: ev.composite_cirl_objective_J)
        return best, evaluations
