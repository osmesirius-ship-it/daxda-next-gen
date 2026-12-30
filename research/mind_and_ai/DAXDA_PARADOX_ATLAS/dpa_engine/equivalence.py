# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA Paradox Atlas (DPA) — Structural Equivalence & Benchmark Evaluation Engine
================================================================================
Author: Nicole Bess
Project: DPA-001
Status: Sprint 2 Workstream C (Precision, Recall, F1 & Ground-Truth Audit)
"""

from typing import Dict, List, Any, Tuple

try:
    from .fingerprint import StructuralFingerprint
except ImportError:
    from fingerprint import StructuralFingerprint

BOOLEAN_FEATURES = [
    "has_self_reference",
    "has_infinite_cardinality_or_regress",
    "has_inductive_tolerance",
    "has_diachronic_mereology",
    "has_retrocausality",
    "has_observer_entropy_coupling",
    "has_asymmetric_conditioning",
    "has_strategic_payoff_inversion",
    "has_non_measurable_decomposition",
]


def compute_structural_similarity(fp1: StructuralFingerprint, fp2: StructuralFingerprint) -> Tuple[float, Dict[str, Any]]:
    """
    Computes continuous structural similarity in [0.0, 1.0] and diagnostic breakdown.
    """
    d1 = fp1.to_dict()
    d2 = fp2.to_dict()

    bool_diffs = [f for f in BOOLEAN_FEATURES if d1[f] != d2[f]]
    bool_hamming = len(bool_diffs)
    bool_agreement = 1.0 - (bool_hamming / len(BOOLEAN_FEATURES))

    if fp1.primary_archetype == "ARCH-UNCLASSIFIED" or fp2.primary_archetype == "ARCH-UNCLASSIFIED":
        arch_score = 0.0
    elif fp1.primary_archetype == fp2.primary_archetype:
        arch_score = 0.35
    elif fp1.primary_archetype in fp2.secondary_archetypes or fp2.primary_archetype in fp1.secondary_archetypes:
        arch_score = 0.18
    else:
        arch_score = 0.0

    regime_match = fp1.consistency_regime == fp2.consistency_regime
    regime_score = 0.25 if regime_match else 0.0

    topo_match = (
        fp1.topology_mode == fp2.topology_mode
        and fp1.topology_mode != "UNCLASSIFIED_SINGLETON_MECHANISM"
    )
    topo_score = 0.30 if topo_match else 0.0

    feat_score = 0.10 * bool_agreement
    total_score = round(arch_score + regime_score + topo_score + feat_score, 4)

    details = {
        "primary_archetypes_match": (
            fp1.primary_archetype == fp2.primary_archetype
            and fp1.primary_archetype != "ARCH-UNCLASSIFIED"
        ),
        "consistency_regimes_match": regime_match,
        "topology_modes_match": topo_match,
        "boolean_hamming_distance": bool_hamming,
        "differentiating_boolean_features": bool_diffs,
        "similarity_score": total_score,
    }
    return total_score, details


def predict_v01_exact_hash(fp1: StructuralFingerprint, fp2: StructuralFingerprint) -> bool:
    """Sprint 1 baseline: predicts equivalence iff full record fingerprint_hash is identical."""
    return fp1.fingerprint_hash == fp2.fingerprint_hash


def predict_coarse_archetype(fp1: StructuralFingerprint, fp2: StructuralFingerprint) -> bool:
    """Coarse baseline: predicts equivalence iff primary archetype matches (excluding UNCLASSIFIED)."""
    if fp1.primary_archetype == "ARCH-UNCLASSIFIED" or fp2.primary_archetype == "ARCH-UNCLASSIFIED":
        return False
    return fp1.primary_archetype == fp2.primary_archetype


def predict_v02_structural_mechanism(fp1: StructuralFingerprint, fp2: StructuralFingerprint) -> bool:
    """
    Sprint 2 Structural Mechanism Classifier:
    Requires shared classified primary archetype, matching consistency regime
    (never equating inconsistent antinomies with consistent theorems), and
    isomorphic formal state-space topology_mode.
    """
    if fp1.primary_archetype == "ARCH-UNCLASSIFIED" or fp2.primary_archetype == "ARCH-UNCLASSIFIED":
        return False
    return fp1.mechanism_hash == fp2.mechanism_hash


def evaluate_against_ground_truth(
    fp_map: Dict[str, StructuralFingerprint],
    ground_truth_pairs: List[Dict[str, Any]],
    predictor_fn,
    model_name: str,
) -> Dict[str, Any]:
    """
    Evaluates a pairwise equivalence predictor against independently labeled ground-truth pairs.
    """
    tp = fp = tn = fn = 0
    tp_pairs = []
    fp_pairs = []
    fn_pairs = []
    tn_count = 0

    for item in ground_truth_pairs:
        id1 = item["paradox_id_1"]
        id2 = item["paradox_id_2"]
        if id1 not in fp_map or id2 not in fp_map:
            continue
        f1 = fp_map[id1]
        f2 = fp_map[id2]
        gt_equiv = bool(item["ground_truth_equivalent"])
        pred_equiv = bool(predictor_fn(f1, f2))
        sim_score, _ = compute_structural_similarity(f1, f2)

        entry_summary = {
            "pair": f"{id1} <-> {id2}",
            "names": f"{f1.canonical_name} <-> {f2.canonical_name}",
            "archetypes": f"{f1.primary_archetype} vs {f2.primary_archetype}",
            "regimes": f"{f1.consistency_regime} vs {f2.consistency_regime}",
            "topologies": f"{f1.topology_mode} vs {f2.topology_mode}",
            "similarity_score": sim_score,
            "literature_basis": item.get("literature_basis", ""),
            "ground_truth_rationale": item.get("rationale", ""),
        }

        if gt_equiv and pred_equiv:
            tp += 1
            tp_pairs.append(entry_summary)
        elif (not gt_equiv) and pred_equiv:
            fp += 1
            fp_pairs.append(entry_summary)
        elif (not gt_equiv) and (not pred_equiv):
            tn += 1
            tn_count += 1
        elif gt_equiv and (not pred_equiv):
            fn += 1
            fn_pairs.append(entry_summary)

    precision = (tp / (tp + fp)) if (tp + fp) > 0 else 0.0
    recall = (tp / (tp + fn)) if (tp + fn) > 0 else 0.0
    f1_score = (2 * precision * recall / (precision + recall)) if (precision + recall) > 0 else 0.0
    fpr = (fp / (fp + tn)) if (fp + tn) > 0 else 0.0
    total = tp + fp + tn + fn
    accuracy = ((tp + tn) / total) if total > 0 else 0.0

    return {
        "model_name": model_name,
        "evaluated_benchmark_pairs": total,
        "confusion_matrix": {
            "true_positives": tp,
            "false_positives": fp,
            "true_negatives": tn,
            "false_negatives": fn,
        },
        "metrics": {
            "precision": round(precision, 4),
            "precision_pct": f"{precision:.2%}" if (tp + fp) > 0 else "0.00% (0 predicted positives)",
            "recall": round(recall, 4),
            "recall_pct": f"{recall:.2%}",
            "f1_score": round(f1_score, 4),
            "false_positive_rate": round(fpr, 4),
            "false_positive_rate_pct": f"{fpr:.2%}",
            "accuracy": round(accuracy, 4),
        },
        "true_positive_pairs": tp_pairs,
        "false_positive_pairs": fp_pairs,
        "false_negative_pairs": fn_pairs,
    }
