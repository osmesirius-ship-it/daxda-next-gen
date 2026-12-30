# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA Paradox Atlas (DPA) — Structural Analysis & Ground-Truth Equivalence Engine v0.2
======================================================================================
Author: Nicole Bess
Project: DPA-001
Status: Sprint 2 Workstream C & Phase 5 Preservation
"""

import pathlib
import json
import itertools
import sys
from typing import List, Dict, Any

BASE_DIR = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from dpa_engine.storage import DPAStorageEngine
from dpa_engine.fingerprint import generate_fingerprint, StructuralFingerprint
from dpa_engine.equivalence import (
    compute_structural_similarity,
    predict_v01_exact_hash,
    predict_coarse_archetype,
    predict_v02_structural_mechanism,
    evaluate_against_ground_truth,
)
from build_ground_truth_benchmark import build_benchmark, INITIAL_35_IDS


def run_structural_analysis(base_dir: pathlib.Path) -> Dict[str, Any]:
    storage = DPAStorageEngine(base_dir)
    records = storage.load_paradoxes()

    analysis_dir = base_dir / "03_ANALYSIS"
    fp_dir = analysis_dir / "structural_fingerprints"
    dep_dir = analysis_dir / "dependency_analysis"
    eq_dir = analysis_dir / "equivalence_tests"
    con_dir = analysis_dir / "contradiction_tests"
    p5_dir = analysis_dir / "phase5_staging"

    for d in [fp_dir, dep_dir, eq_dir, con_dir, p5_dir]:
        d.mkdir(parents=True, exist_ok=True)

    # -------------------------------------------------------------------------
    # 1. Structural Fingerprints Export (65 Verified Records)
    # -------------------------------------------------------------------------
    fingerprints: List[StructuralFingerprint] = []
    fp_map: Dict[str, StructuralFingerprint] = {}
    fp_export = {}

    for r in records:
        fp = generate_fingerprint(r)
        fingerprints.append(fp)
        fp_map[r.paradox_id] = fp
        fp_export[r.paradox_id] = fp.to_dict()

    with open(fp_dir / "fingerprints_v0.2_65.json", "w", encoding="utf-8") as f:
        json.dump(fp_export, f, indent=2, ensure_ascii=False)
    with open(fp_dir / "benchmark_fingerprints.json", "w", encoding="utf-8") as f:
        json.dump(fp_export, f, indent=2, ensure_ascii=False)

    md_fp = [
        "# DAXDA Paradox Atlas — Structural Fingerprint Registry (v0.2)",
        "",
        "**Author:** Nicole Bess  ",
        f"**Verified Corpus Scope:** {len(fingerprints)} Canonical Entries  ",
        "",
        "| Paradox ID | Canonical Name | Primary Archetype | Consistency Regime | Topology Mode | Mechanism Hash (12c) | Fingerprint Hash (12c) |",
        "|---|---|---|---|---|---|---|",
    ]
    for fp in fingerprints:
        md_fp.append(
            f"| `{fp.paradox_id}` | **{fp.canonical_name}** | `{fp.primary_archetype}` | "
            f"`{fp.consistency_regime}` | `{fp.topology_mode}` | "
            f"`{fp.mechanism_hash[:12]}` | `{fp.fingerprint_hash[:12]}` |"
        )
    with open(fp_dir / "README.md", "w", encoding="utf-8") as f:
        f.write("\n".join(md_fp) + "\n")

    # -------------------------------------------------------------------------
    # 2. Dependency Analysis (Premise & Inference Directed Graphs)
    # -------------------------------------------------------------------------
    dependency_graphs = {}
    for r in records:
        graph = {
            "paradox_id": r.paradox_id,
            "canonical_name": r.canonical_name,
            "consistency_regime": fp_map[r.paradox_id].consistency_regime,
            "nodes": [],
            "edges": [],
        }
        for i, a in enumerate(r.assumptions):
            graph["nodes"].append({"id": f"P{i+1}", "label": a, "type": "assumption"})
        for j, rule in enumerate(r.rules):
            r_node = f"R{j+1}"
            graph["nodes"].append({"id": r_node, "label": rule, "type": "inference_rule"})
            for i in range(len(r.assumptions)):
                graph["edges"].append({"from": f"P{i+1}", "to": r_node, "relation": "consumed_by"})
        graph["nodes"].append({
            "id": "CONFLICT_NODE",
            "label": r.conflict_signature,
            "type": fp_map[r.paradox_id].consistency_regime.lower(),
            "formal_expression": r.formal_representation,
        })
        for j in range(len(r.rules)):
            graph["edges"].append({"from": f"R{j+1}", "to": "CONFLICT_NODE", "relation": "derives"})
        dependency_graphs[r.paradox_id] = graph

    with open(dep_dir / "dependencies.json", "w", encoding="utf-8") as f:
        json.dump(dependency_graphs, f, indent=2, ensure_ascii=False)

    # -------------------------------------------------------------------------
    # 3. Full Pairwise Comparison (2,080 Pairs) + 595-Pair Audit + Benchmark Eval
    # -------------------------------------------------------------------------
    benchmark_data = build_benchmark(base_dir)
    gt_pairs = benchmark_data["pairs"]
    gt_595_pairs = [p for p in gt_pairs if p["in_initial_595_subset"]]

    all_pairwise = []
    v01_eq_total_2080 = 0
    v02_eq_total_2080 = 0
    coarse_eq_total_2080 = 0

    v01_eq_595 = 0
    v02_eq_595 = 0
    coarse_eq_595 = 0
    v02_predicted_equivalent_pairs_2080 = []

    for fp1, fp2 in itertools.combinations(fingerprints, 2):
        in_595 = (fp1.paradox_id in INITIAL_35_IDS) and (fp2.paradox_id in INITIAL_35_IDS)
        sim_score, sim_details = compute_structural_similarity(fp1, fp2)

        p_v01 = predict_v01_exact_hash(fp1, fp2)
        p_coarse = predict_coarse_archetype(fp1, fp2)
        p_v02 = predict_v02_structural_mechanism(fp1, fp2)

        if p_v01:
            v01_eq_total_2080 += 1
            if in_595:
                v01_eq_595 += 1
        if p_coarse:
            coarse_eq_total_2080 += 1
            if in_595:
                coarse_eq_595 += 1
        if p_v02:
            v02_eq_total_2080 += 1
            if in_595:
                v02_eq_595 += 1
            v02_predicted_equivalent_pairs_2080.append({
                "pair": f"{fp1.paradox_id} <-> {fp2.paradox_id}",
                "names": f"{fp1.canonical_name} <-> {fp2.canonical_name}",
                "primary_archetype": fp1.primary_archetype,
                "consistency_regime": fp1.consistency_regime,
                "topology_mode": fp1.topology_mode,
                "similarity_score": sim_score,
                "in_initial_595": in_595,
            })

        all_pairwise.append({
            "pair": f"{fp1.paradox_id} vs {fp2.paradox_id}",
            "names": f"{fp1.canonical_name} <-> {fp2.canonical_name}",
            "primary_archetypes": f"{fp1.primary_archetype} vs {fp2.primary_archetype}",
            "consistency_regimes": f"{fp1.consistency_regime} vs {fp2.consistency_regime}",
            "topology_modes": f"{fp1.topology_mode} vs {fp2.topology_mode}",
            "similarity_score": sim_score,
            "boolean_hamming_distance": sim_details["boolean_hamming_distance"],
            "v01_exact_hash_equivalent": p_v01,
            "v02_structural_equivalent": p_v02,
            "in_initial_595_subset": in_595,
        })

    # Benchmark Evaluations (Full 100-Pair Ground Truth)
    eval_v01_100 = evaluate_against_ground_truth(fp_map, gt_pairs, predict_v01_exact_hash, "Model 1: v0.1 Exact Fingerprint Hash")
    eval_coarse_100 = evaluate_against_ground_truth(fp_map, gt_pairs, predict_coarse_archetype, "Model 2: Coarse Primary-Archetype Grouping")
    eval_v02_100 = evaluate_against_ground_truth(fp_map, gt_pairs, predict_v02_structural_mechanism, "Model 3: v0.2 Structural Mechanism & Topology Classifier")

    # Benchmark Evaluations (Initial 595-Pair Subset Audit)
    eval_v01_595 = evaluate_against_ground_truth(fp_map, gt_595_pairs, predict_v01_exact_hash, "Model 1 (on Initial 595 Subset): v0.1 Exact Fingerprint Hash")
    eval_v02_595 = evaluate_against_ground_truth(fp_map, gt_595_pairs, predict_v02_structural_mechanism, "Model 3 (on Initial 595 Subset): v0.2 Structural Mechanism Classifier")

    validation_report = {
        "project_id": "DPA-001",
        "sprint": "Sprint 2 — Workstream C Equivalence Validation",
        "research_owner": "Nicole Bess",
        "corpus_size": len(fingerprints),
        "total_pairwise_comparisons": len(all_pairwise),
        "audit_of_initial_595_pairs": {
            "total_pairs_in_35_corpus": 595,
            "v01_exact_hash_predicted_equivalents": v01_eq_595,
            "coarse_archetype_predicted_equivalents": coarse_eq_595,
            "v02_structural_predicted_equivalents": v02_eq_595,
            "critical_audit_finding": (
                "Under Sprint 1 v0.1 exact-hash comparison, 0 of 595 pairs were classified as equivalent "
                "because fingerprint_hash hashed record-specific assumption/rule counts. Consequently, v0.1 achieved "
                "0 false positives solely by declaring every pair non-equivalent (0.00% recall on the 5 ground-truth "
                "equivalent pairs already present in the 35-record subset)."
            ),
            "v01_metrics_on_595_labeled_subset": eval_v01_595["metrics"],
            "v01_confusion_matrix_on_595_subset": eval_v01_595["confusion_matrix"],
            "v02_metrics_on_595_labeled_subset": eval_v02_595["metrics"],
            "v02_confusion_matrix_on_595_subset": eval_v02_595["confusion_matrix"],
        },
        "full_2080_pair_corpus_summary": {
            "total_pairs_in_65_corpus": len(all_pairwise),
            "v01_exact_hash_predicted_equivalents": v01_eq_total_2080,
            "coarse_archetype_predicted_equivalents": coarse_eq_total_2080,
            "v02_structural_predicted_equivalents": v02_eq_total_2080,
            "v02_predicted_equivalent_pairs": v02_predicted_equivalent_pairs_2080,
        },
        "ground_truth_benchmark_100_evaluation": {
            "total_benchmark_pairs": len(gt_pairs),
            "ground_truth_positives": benchmark_data["positive_equivalent_pairs"],
            "ground_truth_hard_negatives": benchmark_data["negative_non_equivalent_pairs"],
            "model_1_v01_exact_hash": eval_v01_100,
            "model_2_coarse_archetype": eval_coarse_100,
            "model_3_v02_structural_mechanism": eval_v02_100,
        },
    }

    with open(eq_dir / "sprint2_equivalence_validation_report.json", "w", encoding="utf-8") as f:
        json.dump(validation_report, f, indent=2, ensure_ascii=False)

    with open(eq_dir / "pairwise_equivalence_results_v0.2_2080.json", "w", encoding="utf-8") as f:
        json.dump({
            "corpus_size": len(fingerprints),
            "total_pairwise_comparisons": len(all_pairwise),
            "v02_structural_equivalent_count": v02_eq_total_2080,
            "comparisons": all_pairwise,
        }, f, indent=2, ensure_ascii=False)

    # Markdown Equivalence Validation Report
    m1 = eval_v01_100["confusion_matrix"]
    m2 = eval_coarse_100["confusion_matrix"]
    m3 = eval_v02_100["confusion_matrix"]
    met1 = eval_v01_100["metrics"]
    met2 = eval_coarse_100["metrics"]
    met3 = eval_v02_100["metrics"]

    eq_md = [
        "# DAXDA Paradox Atlas — Structural Equivalence Validation & Ground-Truth Audit (Sprint 2)",
        "",
        "**Author:** Nicole Bess  ",
        f"**Active Verified Corpus:** {len(fingerprints)} Records ($\\binom{{65}}{{2}} = {len(all_pairwise)}$ Pairwise Comparisons)  ",
        f"**Independently Labeled Ground-Truth Benchmark:** {len(gt_pairs)} Pairs ({benchmark_data['positive_equivalent_pairs']} Positive Isomorphisms, {benchmark_data['negative_non_equivalent_pairs']} Intra-Domain / Theorem-vs-Antinomy Hard Negatives)  ",
        "",
        "---",
        "",
        "## 1. Audit of the Prior 595-Pair `0.0000%` Collision Claim",
        "",
        "Scrutiny of the Phase 1.1 pairwise comparison engine confirmed a critical methodological flaw in `v0.1`:",
        "- **Why `v0.1` reported `0.0000%` collisions:** `v0.1` tested exact equality of `fingerprint_hash`, which hashed surface `assumption_count` and `rule_count` alongside structural flags. It classified **0 out of 595 pairs** as equivalent.",
        "- **Missing Recall:** Within those initial 595 pairs, **5 literature-established positive equivalences** were already present (*Liar $\\leftrightarrow$ Grelling–Nelson*, *Russell $\\leftrightarrow$ Grelling–Nelson*, *Russell $\\leftrightarrow$ Cantor*, *Cantor $\\leftrightarrow$ Burali-Forti*, *Prisoner's Dilemma $\\leftrightarrow$ Tragedy of the Commons*). `v0.1` missed all 5 (`TP = 0, FN = 5, Recall = 0.00%`).",
        "- **Resolution in `v0.2`:** `fingerprint.py` now decouples record-level `fingerprint_hash` (reproducibility) from `mechanism_hash` (`primary_archetype` + `consistency_regime` + `topology_mode`), enabling genuine cross-record structural equivalence detection while rejecting false equivalences.",
        "",
        "---",
        "",
        "## 2. Precision, Recall & F1 Evaluation on the 100-Pair Ground-Truth Benchmark",
        "",
        "| Equivalence Model | Predicted Equiv (of 2,080) | TP | FP | TN | FN | Precision | Recall | F1 Score |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|",
        f"| **Model 1: `v0.1` Exact Fingerprint Hash** | {v01_eq_total_2080} | {m1['true_positives']} | {m1['false_positives']} | {m1['true_negatives']} | {m1['false_negatives']} | {met1['precision_pct']} | {met1['recall_pct']} | **{met1['f1_score']:.4f}** |",
        f"| **Model 2: Coarse Archetype-Only Baseline** | {coarse_eq_total_2080} | {m2['true_positives']} | {m2['false_positives']} | {m2['true_negatives']} | {m2['false_negatives']} | {met2['precision_pct']} | {met2['recall_pct']} | **{met2['f1_score']:.4f}** |",
        f"| **Model 3: `v0.2` Structural Mechanism Classifier** | **{v02_eq_total_2080}** | **{m3['true_positives']}** | **{m3['false_positives']}** | **{m3['true_negatives']}** | **{m3['false_negatives']}** | **{met3['precision_pct']}** | **{met3['recall_pct']}** | **{met3['f1_score']:.4f}** |",
        "",
        "---",
        "",
        "## 3. Error Analysis of `v0.2` Structural Mechanism Classifier",
        "",
        "### 3.1 Independently Confirmed True Positives (`TP`)",
    ]
    for item in eval_v02_100["true_positive_pairs"]:
        eq_md.append(f"- **`{item['pair']}`** ({item['names']}) — Topology: `{item['topologies'].split(' vs ')[0]}` *(Ref: {item['literature_basis']})*")

    eq_md.extend([
        "",
        "### 3.2 False Positives (`FP` — Over-Merged Boundary Cases)",
    ])
    if eval_v02_100["false_positive_pairs"]:
        for item in eval_v02_100["false_positive_pairs"]:
            eq_md.append(f"- **`{item['pair']}`** ({item['names']}) — Both share `{item['topologies'].split(' vs ')[0]}`; however, literature separates material substrate replacement/reassembly from substrate-destroying informational replication *(Ref: {item['literature_basis']})*.")
    else:
        eq_md.append("- None on current benchmark.")

    eq_md.extend([
        "",
        "### 3.3 False Negatives (`FN` — Known Equivalences Missed by `v0.2`)",
    ])
    for item in eval_v02_100["false_negative_pairs"]:
        eq_md.append(
            f"- **`{item['pair']}`** ({item['names']}) — Missed because `{item['archetypes']}` / `{item['topologies']}` split across Ramsey's semantic-vs-set boundary or cardinal-vs-ordinal rank formulation *(Ref: {item['literature_basis']})*."
        )

    with open(eq_dir / "README.md", "w", encoding="utf-8") as f:
        f.write("\n".join(eq_md) + "\n")

    # -------------------------------------------------------------------------
    # 4. Contradiction vs. Limitative Theorem Classification Export
    # -------------------------------------------------------------------------
    contra_tests = []
    for r in records:
        fp = fp_map[r.paradox_id]
        contra_tests.append({
            "paradox_id": r.paradox_id,
            "canonical_name": r.canonical_name,
            "record_type": r.record_type,
            "primary_archetype": fp.primary_archetype,
            "consistency_regime": fp.consistency_regime,
            "topology_mode": fp.topology_mode,
            "conflict_signature": r.conflict_signature,
            "formal_representation": r.formal_representation,
            "is_genuine_inconsistent_antinomy": fp.consistency_regime == "ANTINOMY_INCONSISTENT",
            "is_consistent_formal_theorem": fp.consistency_regime == "LIMITATIVE_THEOREM_CONSISTENT",
        })

    with open(con_dir / "contradiction_classification.json", "w", encoding="utf-8") as f:
        json.dump(contra_tests, f, indent=2, ensure_ascii=False)

    # -------------------------------------------------------------------------
    # 5. Phase 5 Staging Inventory (Preserving Math Artifacts Without Premature Claims)
    # -------------------------------------------------------------------------
    p5_md = [
        "# DAXDA Paradox Atlas — Phase 5 Mathematical Staging Archive",
        "",
        "**Project ID:** DPA-001  ",
        "**Research Owner:** Nicole Bess  ",
        "**Governance Constraint 5:** *No universal minimal conflict basis is claimed or initiated prior to completing the 100-entry foundational corpus.*  ",
        "",
        "## Preserved Analytical Foundations",
        "1. **Deterministic Structural Fingerprints (`v0.2`):** `../structural_fingerprints/fingerprints_v0.2_65.json` (65 records).",
        "2. **Topological Comparison Mode (`mechanism_hash` & `topology_mode`):** Decoupled from record-specific counts and benchmarked at Precision/Recall/F1 in `../equivalence_tests/sprint2_equivalence_validation_report.json`.",
        "3. **Premise-to-Rule Dependency DAGs:** `../dependency_analysis/dependencies.json` (65 directed premise/inference graphs).",
        "4. **Historical Snapshot Preservation:** `../equivalence_tests/pairwise_equivalence_results_v0.1_595_snapshot.json`.",
        "5. **Candidate Formalisms Staged for Post-100 Testing:**",
        "   - *Lawvere Fixed-Point / Category-Theoretic Adjoint Mappings:* Candidate unifying lens for the cross-archetype false negative `DPA-MAT-000002 <-> DPA-LOG-000014` (*Russell <-> Grelling–Nelson*) and `ARCH-01` vs `ARCH-17` diagonal duality (Yanofsky 2003).",
        "   - *Clifford Multivector Grade Projections ($Cl(7,0)$ external read-only experiments):* Preserved in standalone DAXDA-NEXTGEN research reports; held strictly separate from corpus classification until $N \\ge 100$ empirical validation.",
    ]
    with open(p5_dir / "README.md", "w", encoding="utf-8") as f:
        f.write("\n".join(p5_md) + "\n")

    print(
        f"Sprint 2 Analysis Complete: {len(all_pairwise)} pairs analyzed | "
        f"v0.2 Equivalent Pairs (of 2080) = {v02_eq_total_2080} | "
        f"Benchmark P={met3['precision_pct']}, R={met3['recall_pct']}, F1={met3['f1_score']:.4f}"
    )
    return validation_report


if __name__ == "__main__":
    run_structural_analysis(BASE_DIR)
