# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA Paradox Atlas (DPA) — Structural Fingerprint Engine v0.2
==============================================================
Author: Nicole Bess
Project: DPA-001
Status: Sprint 2 Hardened (Decoupled Identity Hash vs Mechanism Vector)
"""

from dataclasses import dataclass, asdict
from typing import Dict, List, Any
import hashlib
import json

try:
    from .models import ParadoxRecord
except ImportError:
    from models import ParadoxRecord


@dataclass
class StructuralFingerprint:
    paradox_id: str
    canonical_name: str
    primary_archetype: str
    secondary_archetypes: List[str]
    consistency_regime: str
    contradiction_type: str
    topology_mode: str
    has_self_reference: bool
    has_infinite_cardinality_or_regress: bool
    has_inductive_tolerance: bool
    has_diachronic_mereology: bool
    has_retrocausality: bool
    has_observer_entropy_coupling: bool
    has_asymmetric_conditioning: bool
    has_strategic_payoff_inversion: bool
    has_non_measurable_decomposition: bool
    assumption_count: int
    rule_count: int
    formal_token_length: int
    mechanism_hash: str
    fingerprint_hash: str

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


def _derive_consistency_regime(record: ParadoxRecord, primary: str) -> str:
    """
    Separates genuine inconsistencies/antinomies from consistent formal theorems,
    probabilistic conditioning puzzles, and strategic equilibrium tensions (Constraint 4).
    """
    sig_lower = record.conflict_signature.lower()
    if primary in ["ARCH-01", "ARCH-02", "ARCH-18"]:
        return "ANTINOMY_INCONSISTENT"
    if primary == "ARCH-17":
        return "LIMITATIVE_THEOREM_CONSISTENT"
    if record.record_type == "Mathematical paradox or counterintuitive theorem" and primary not in ["ARCH-09", "ARCH-19"]:
        return "LIMITATIVE_THEOREM_CONSISTENT"
    if primary == "ARCH-09" or (primary == "ARCH-14" and record.discipline == "DEC"):
        return "STRATEGIC_EQUILIBRIUM_TENSION"
    if primary in ["ARCH-11", "ARCH-19"]:
        return "AXIOMATIC_DECISION_VIOLATION"
    if record.record_type == "Probability puzzle" or (
        primary == "ARCH-08"
        and "justified true belief" not in sig_lower
        and "epistemic alignment" not in sig_lower
    ):
        return "PROBABILISTIC_CONDITIONING"
    if record.record_type in ["Empirical anomaly", "Historical or unresolved problem"] or primary in ["ARCH-07", "ARCH-12", "ARCH-13"]:
        return "PHYSICAL_OR_HORIZON_TENSION"
    return "METAPHYSICAL_OR_EPISTEMIC_TENSION"


def _derive_topology_mode(record: ParadoxRecord, primary: str) -> str:
    """
    Extracts the mathematical/logical state-space topology of the conflict mechanism
    independent of surface prose, assumption counts, or record identifiers.
    """
    form_lower = record.formal_representation.lower()
    sig_lower = record.conflict_signature.lower()
    rules_lower = " ".join(record.rules).lower()

    if primary == "ARCH-UNCLASSIFIED":
        return "UNCLASSIFIED_SINGLETON_MECHANISM"

    if primary == "ARCH-01":
        if "c \\to y" in form_lower or "without using negation" in sig_lower or "contraction" in rules_lower:
            return "NEGATION_FREE_CONDITIONAL_CONTRACTION"
        if "\\forall k > n" in form_lower or "cyclic-free" in sig_lower:
            return "ACYCLIC_INFINITE_DAG_CHAIN"
        if "\\min" in form_lower or "definab" in sig_lower or "denotat" in sig_lower:
            return "FINITE_DEFINABILITY_DIAGONALIZATION"
        return "MONADIC_TRUTH_SATISFACTION_DIAGONAL"

    if primary == "ARCH-02":
        if "ordinal" in form_lower or "well-founded" in sig_lower or "descending" in sig_lower:
            return "WELL_FOUNDED_ORDINAL_RANK_TOTALITY"
        return "UNRESTRICTED_MEMBERSHIP_COMPREHENSION"

    if primary == "ARCH-17":
        if "reflection" in sig_lower or "derivability" in rules_lower or ("prov" in form_lower and "\\to \\phi" in form_lower):
            return "MODAL_PROVABILITY_REFLECTION"
        return "DIAGONAL_UNDECIDABILITY_REDUCTIO"

    if primary == "ARCH-03":
        if "\\int" in form_lower:
            return "ASYMPTOTIC_IMPROPER_INTEGRAL"
        if "bijection" in sig_lower or "2n" in form_lower:
            return "DEDEKIND_TRANSFINITE_BIJECTION"
        if "oscillat" in sig_lower or "(-1)^n" in form_lower or "alternating" in sig_lower:
            return "OSCILLATORY_DIVERGENT_SUPERTASK"
        if "durationless" in sig_lower or "instantaneous rest" in sig_lower:
            return "DURATIONLESS_INSTANT_LOCUS"
        return "CONVERGENT_GEOMETRIC_SUPERTASK"

    if primary == "ARCH-04":
        return "INDUCTIVE_TOLERANCE_CHAIN"

    if primary == "ARCH-05":
        if "synchronic" in sig_lower or "modal" in sig_lower:
            return "SYNCHRONIC_MODAL_COINCIDENCE"
        if "multiplicity" in sig_lower or "1000" in form_lower or "shedding" in sig_lower:
            return "EXTENSIONAL_BOUNDARY_MULTIPLICITY"
        return "DIACHRONIC_CONTINUITY_FISSION"

    if primary == "ARCH-06":
        if "retrocausal" in sig_lower or "timelike curve" in sig_lower:
            return "CLOSED_TIMELIKE_RETROCAUSAL_LOOP"
        return "MINKOWSKI_PROPER_TIME_ASYMMETRY"

    if primary == "ARCH-07":
        if "unitar" in sig_lower or "\\rho" in form_lower:
            return "HORIZON_UNITARITY_ENTANGLEMENT"
        return "MAXWELLIAN_MEASUREMENT_ERASURE"

    if primary == "ARCH-08":
        if "improper" in sig_lower or "\\frac{5}{4}" in form_lower or "5/4" in form_lower:
            return "IMPROPER_UNIFORM_PRIOR_EXCHANGE"
        if "collider" in sig_lower or "x \\lor y" in form_lower:
            return "CAUSAL_COLLIDER_SELECTION_BIAS"
        if "indexical" in sig_lower or "self-locating" in sig_lower:
            return "CENTERED_INDEXICAL_CREDENCE_SPLIT"
        if "justified true belief" in sig_lower or "epistemic alignment" in sig_lower:
            return "ACCIDENTAL_JUSTIFICATION_LUCK"
        return "DISCRETE_PROTOCOL_POSTERIOR_ASYMMETRY"

    if primary == "ARCH-09":
        if "network" in sig_lower or "routing" in sig_lower or "wardrop" in rules_lower:
            return "DIRECTED_NETWORK_CONGESTION_FLOW"
        return "SYMMETRIC_DOMINANT_DEFECTION_GAME"

    if primary == "ARCH-10":
        if "so(3)" in form_lower or "free" in sig_lower or "rotation" in sig_lower:
            return "NON_AMENABLE_FREE_GROUP_ISOMETRY"
        if "coset" in sig_lower or "translation" in sig_lower or "\\mathbb{q}" in form_lower:
            return "AMENABLE_QUOTIENT_SIGMA_OBSTRUCTION"
        return "GEOMETRIC_INDIFFERENCE_PRIOR_AMBIGUITY"

    if primary == "ARCH-11":
        return "PREDICTIVE_CAUSAL_EVIDENTIAL_BIFURCATION"

    if primary == "ARCH-12":
        if "starlight" in sig_lower or "4\\pi r^2" in form_lower:
            return "PHOTOMETRIC_SHELL_INTEGRATION_HORIZON"
        return "ASTROBIOLOGICAL_COLONIZATION_HORIZON"

    if primary == "ARCH-13":
        if "local realism" in sig_lower or "bell" in record.resolution_status.lower():
            return "NONLOCAL_BELL_ENTANGLEMENT_CORRELATION"
        return "MACROSCOPIC_UNITARY_SUPERPOSITION"

    if primary == "ARCH-14":
        return "FINITE_HORIZON_BACKWARD_INDUCTION"

    if primary == "ARCH-15":
        if "\\diamond" in form_lower or "knowability" in sig_lower:
            return "MODAL_EPISTEMIC_OMNISCIENCE_COLLAPSE"
        return "PRAGMATIC_DOXASTIC_ASSERTABILITY_COLLAPSE"

    if primary == "ARCH-16":
        if "dictator" in form_lower or "ordinal" in sig_lower:
            return "ORDINAL_WELFARE_AXIOM_IMPOSSIBILITY"
        return "WEIGHTED_CONTINGENCY_MARGINAL_REVERSAL"

    if primary == "ARCH-18":
        return "LOCKEAN_CONJUNCTIVE_CLOSURE_FAILURE"

    if primary == "ARCH-19":
        if "ambiguity" in sig_lower or "sure-thing" in rules_lower:
            return "KNIGHTIAN_AMBIGUITY_NON_ADDITIVE_PRIOR"
        if "\\infty" in form_lower or "divergent" in sig_lower:
            return "UNBOUNDED_MONETARY_EXPECTATION_SERIES"
        return "OBJECTIVE_RISK_INDEPENDENCE_VIOLATION"

    if primary == "ARCH-20":
        if "contrapos" in sig_lower or "\\neg b" in form_lower:
            return "CONTRAPOSITIVE_EQUIVALENCE_CONFIRMATION"
        return "TIME_INDEXED_NON_PROJECTIBLE_PREDICATE"

    return f"STANDARD_{primary}"


def generate_fingerprint(record: ParadoxRecord) -> StructuralFingerprint:
    """
    Computes a deterministic structural fingerprint for a given paradox record.
    Produces both:
      - mechanism_hash: Invariant across surface presentation (assumption/rule counts),
        used for structural equivalence evaluation.
      - fingerprint_hash: Full record-level structural state hash, used for
        deterministic reproducibility verification.
    """
    primary = record.archetypes.get("primary", "ARCH-UNCLASSIFIED")
    secondary = record.archetypes.get("secondary", [])

    has_self_ref = primary in ["ARCH-01", "ARCH-02", "ARCH-14", "ARCH-17"] or any(
        s in ["ARCH-01", "ARCH-02", "ARCH-17"] for s in secondary
    )
    has_inf = (
        primary in ["ARCH-02", "ARCH-03", "ARCH-10"]
        or "inf" in record.formal_representation.lower()
        or "aleph" in record.formal_representation.lower()
        or "\\mathbb{n}" in record.formal_representation.lower()
    )
    has_ind_tol = primary == "ARCH-04" or "ARCH-04" in secondary
    has_mereology = primary == "ARCH-05" or "ARCH-05" in secondary
    has_retro = (primary == "ARCH-06" and "retrocausal" in record.conflict_signature.lower()) or "ARCH-06" in secondary
    has_entropy = primary == "ARCH-07" or "ARCH-07" in secondary
    has_asym_cond = primary == "ARCH-08" or "ARCH-08" in secondary
    has_payoff_inv = primary == "ARCH-09" or "ARCH-09" in secondary
    has_non_meas = primary == "ARCH-10" or "ARCH-10" in secondary

    contradiction_mapping = {
        "ARCH-01": "DIAGONAL_NEGATION",
        "ARCH-02": "IMPREDICATIVE_COMPREHENSION",
        "ARCH-03": "INFINITARY_CONVERGENCE_LIMIT",
        "ARCH-04": "SORITICAL_BOUNDARY_EROSION",
        "ARCH-05": "MEREOLOGICAL_IDENTITY_BRANCH",
        "ARCH-06": "SPACETIME_CAUSAL_OR_METRIC_ASYMMETRY",
        "ARCH-07": "THERMODYNAMIC_ENTROPY_OBSERVER",
        "ARCH-08": "BAYESIAN_POSTERIOR_DIVERGENCE",
        "ARCH-09": "NASH_PARETO_INVERSION",
        "ARCH-10": "MEASURE_INVARIANCE_OBSTRUCTION",
        "ARCH-11": "CAUSAL_EVIDENTIAL_SPLIT",
        "ARCH-12": "OBSERVATION_SELECTION_VOID",
        "ARCH-13": "QUANTUM_SUPERPOSITION_OR_NONLOCALITY",
        "ARCH-14": "BACKWARD_INDUCTION_COLLAPSE",
        "ARCH-15": "INTENSIONAL_OPACITY_COLLAPSE",
        "ARCH-16": "AGGREGATION_NON_PRESERVATION",
        "ARCH-17": "CONSTRUCTIVE_DIAGONAL_LIMIT_THEOREM",
        "ARCH-18": "LOCKEAN_CONJUNCTIVE_CLOSURE_CONFLICT",
        "ARCH-19": "EXPECTED_UTILITY_AXIOM_VIOLATION",
        "ARCH-20": "INDUCTIVE_CONFIRMATION_INVARIANCE_FAILURE",
        "ARCH-UNCLASSIFIED": "UNCLASSIFIED_SINGLETON_TENSION",
    }
    c_type = contradiction_mapping.get(primary, "COMPLEX_MULTIVARIATE_TENSION")
    consistency_regime = _derive_consistency_regime(record, primary)
    topo_mode = _derive_topology_mode(record, primary)

    mechanism_payload = {
        "primary_archetype": primary,
        "consistency_regime": consistency_regime,
        "contradiction_type": c_type,
        "topology_mode": topo_mode,
    }
    mechanism_str = json.dumps(mechanism_payload, sort_keys=True, separators=(",", ":"))
    mech_hash = hashlib.sha256(mechanism_str.encode("utf-8")).hexdigest()

    full_payload = {
        **mechanism_payload,
        "secondary_archetypes": sorted(secondary),
        "has_self_reference": has_self_ref,
        "has_infinite_cardinality_or_regress": has_inf,
        "has_inductive_tolerance": has_ind_tol,
        "has_diachronic_mereology": has_mereology,
        "has_retrocausality": has_retro,
        "has_observer_entropy_coupling": has_entropy,
        "has_asymmetric_conditioning": has_asym_cond,
        "has_strategic_payoff_inversion": has_payoff_inv,
        "has_non_measurable_decomposition": has_non_meas,
        "assumption_count": len(record.assumptions),
        "rule_count": len(record.rules),
        "formal_token_length": len(record.formal_representation),
    }
    canonical_str = json.dumps(full_payload, sort_keys=True, separators=(",", ":"))
    fp_hash = hashlib.sha256(canonical_str.encode("utf-8")).hexdigest()

    return StructuralFingerprint(
        paradox_id=record.paradox_id,
        canonical_name=record.canonical_name,
        primary_archetype=primary,
        secondary_archetypes=sorted(secondary),
        consistency_regime=consistency_regime,
        contradiction_type=c_type,
        topology_mode=topo_mode,
        has_self_reference=has_self_ref,
        has_infinite_cardinality_or_regress=has_inf,
        has_inductive_tolerance=has_ind_tol,
        has_diachronic_mereology=has_mereology,
        has_retrocausality=has_retro,
        has_observer_entropy_coupling=has_entropy,
        has_asymmetric_conditioning=has_asym_cond,
        has_strategic_payoff_inversion=has_payoff_inv,
        has_non_measurable_decomposition=has_non_meas,
        assumption_count=len(record.assumptions),
        rule_count=len(record.rules),
        formal_token_length=len(record.formal_representation),
        mechanism_hash=mech_hash,
        fingerprint_hash=fp_hash,
    )
