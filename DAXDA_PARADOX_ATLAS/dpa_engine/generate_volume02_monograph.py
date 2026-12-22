# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA Paradox Atlas (DPA) — Volume II Monograph Generator (Consuming Master Corpus)
===================================================================================
Author: Nicole Bess
Project: DPA-001
Status: Sprint 2 Workstream E (Synchronizes Volume II directly from 01_CORPUS)
"""

import pathlib
import json
import sys

HERE = pathlib.Path(__file__).resolve().parent
BASE_DIR = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(BASE_DIR))

from storage import DPAStorageEngine
from fingerprint import generate_fingerprint


def generate_volume_02(base_dir: pathlib.Path):
    storage = DPAStorageEngine(base_dir)
    paradoxes = storage.load_paradoxes()
    sources = storage.load_sources()
    disputed = storage.load_disputed()
    rejected = storage.load_rejected()

    eq_report_path = base_dir / "03_ANALYSIS" / "equivalence_tests" / "sprint2_equivalence_validation_report.json"
    eq_report = json.loads(eq_report_path.read_text(encoding="utf-8"))

    source_by_id = {s.source_id: s for s in sources}

    # Volume I holds the initial 10 benchmarks; Volume II holds the 55 expansion records (Tranches 1 & 2)
    expansion_records = paradoxes[10:]
    tranche_1 = expansion_records[:25]
    tranche_2 = expansion_records[25:]

    m1 = eq_report["ground_truth_benchmark_100_evaluation"]["model_1_v01_exact_hash"]
    m2 = eq_report["ground_truth_benchmark_100_evaluation"]["model_2_coarse_archetype"]
    m3 = eq_report["ground_truth_benchmark_100_evaluation"]["model_3_v02_structural_mechanism"]

    lines = [
        "# DAXDA Paradox Atlas: A Structural Corpus of Human and Formal Antinomies",
        "",
        "## Volume II: Phase 1 Corpus Expansion (Records 011–065), Independent Validation Gate & Equivalence Audit",
        "",
        "**Author & Principal Investigator:** Nicole Bess  ",
        "**Series:** DAXDA Research Publications (Monograph DPA-001, Vol. II)  ",
        "**Publication Version:** 0.3.0 (Sprint 2 — 65 Verified Corpus Milestone)  ",
        "**Platform:** DAXDA Hybrid Research System  ",
        f"**Authoritative Corpus Scope:** {len(paradoxes)} Verified Records (10 Vol. I + 55 Vol. II) | {len(sources)} Primary Historical Sources | {len(disputed)} Quarantined Disputed | {len(rejected)} Rejected Controls  ",
        "",
        "---",
        "",
        "## Abstract",
        "",
        "Volume I of the *DAXDA Paradox Atlas* established the epistemological charter and the initial ten benchmark records. Volume II documents the first two expansion tranches of Phase 1, scaling the verified corpus from 10 to **65 primary-source-verified entries** across seven domains: Mathematical Logic (`LOG`), Computation & Algorithmic Information Theory (`CMP`), Set Theory & Pure Mathematics (`MAT`), Theoretical Physics (`PHY`), Metaphysics & Epistemology (`PHI`), Probability (`PRB`), and Decision & Game Theory (`DEC`).",
        "",
        "To prevent pre-committed taxonomic categories from biasing incoming evidence, Sprint 2 introduced a **Five-Stage Independent Validation Gate** prior to corpus admission. Independent review overturned twelve tentative candidate classifications, preserved three singleton mechanisms as `ARCH-UNCLASSIFIED` (*Skolem's Paradox*, *Carroll's Tortoise*, *Davidson's Swampman*), proposed four multi-member candidate archetypes (`ARCH-17`–`ARCH-20`), strictly separated consistent limitative theorems from inconsistent antinomies (Constraint 4), and quarantined two historically or formally disputed entries (*Protagoras vs. Euathlus*, *The Epimenides Paradox*).",
        "",
        "Finally, Volume II audits and replaces the Sprint 1 exact-hash collision metric—which achieved zero false positives only by predicting zero equivalences (`0.00%` recall)—with a decoupled **Structural Mechanism Classifier (`v0.2`)** evaluated against an independently literature-labeled 100-pair benchmark, achieving **94.12% Precision**, **88.89% Recall**, and **0.9143 F1** across $\\binom{65}{2} = 2,080$ pairwise comparisons. In accordance with project governance, no universal minimal conflict basis is claimed prior to completion of the 100-record foundational corpus.",
        "",
        "---",
        "",
        "## Part I — Tranche 1 Extensions (Records 011–035)",
        "",
    ]

    def append_record_block(idx_num: int, rec):
        fp = generate_fingerprint(rec)
        src_strs = []
        for sid in rec.sources:
            s = source_by_id.get(sid)
            if s:
                src_strs.append(f"{s.author} ({s.publication_date}), *{s.title}*, {s.volume_issue_pages} [`{s.source_id}`, Tier {s.tier}]")
        frag_note = (
            f" *(Fragmentary transmission; attribution confidence = {rec.verification.attribution_confidence_score:.2f})*"
            if rec.verification.is_fragmentary_transmission
            else ""
        )
        sec_str = f" (Secondary: `{', '.join(rec.archetypes.get('secondary', []))}`)" if rec.archetypes.get("secondary") else ""

        lines.extend([
            f"### {idx_num:02d}. `{rec.paradox_id}`: {rec.canonical_name}",
            f"- **Research Object Type:** `{rec.record_type}` | **Consistency Regime:** `{fp.consistency_regime}`",
            f"- **Discipline:** `{rec.discipline}` | **Archetype:** `{rec.archetypes.get('primary')}`{sec_str} | **Topology Mode:** `{fp.topology_mode}`",
            f"- **Originator & Earliest Documentation:** {rec.originator} ({rec.first_documented}){frag_note}",
            f"- **Primary Sources:** {'; '.join(src_strs)}",
            f"- **Historical / Canonical Formulation:** *\"{rec.original_formulation}\"*",
            "- **Formal Expression:**",
            f"  $${rec.formal_representation}$$",
            f"- **Conflict Signature:** {rec.conflict_signature}",
            f"- **Resolution & Epistemic Status:** {rec.resolution_status}",
            "",
        ])

    for idx, r in enumerate(tranche_1, 11):
        append_record_block(idx, r)

    lines.extend([
        "---",
        "",
        "## Part II — Sprint 2 Validated Extensions (Records 036–065)",
        "",
        "All thirty records below were admitted through the Five-Stage Independent Validation Gate across Set Theory, Metaphysics, Probability, Epistemology, Logic, and Computation.",
        "",
    ])

    for idx, r in enumerate(tranche_2, 36):
        append_record_block(idx, r)

    lines.extend([
        "---",
        "",
        "## Part III — Quarantined Disputed Candidates & Rejected Negative Controls",
        "",
        "### 3.1 Quarantined Disputed Records (`01_CORPUS/disputed_candidates.jsonl`)",
        "",
    ])
    for d in disputed:
        lines.extend([
            f"#### `{d.candidate_id}` / `{d.paradox_id}`: {d.canonical_name}",
            f"- **Attributed Originators:** {d.attributed_originators}",
            f"- **Earliest Attestation:** {d.earliest_attestation}",
            f"- **Dispute Category:** {d.dispute_category}",
            "- **Competing Scholarly Accounts:**",
        ])
        for acc in d.competing_accounts:
            lines.append(f"  - {acc}")
        lines.extend([
            f"- **Formal Gate Assessment:** {d.formal_assessment}",
            "",
        ])

    lines.extend([
        "### 3.2 Rejected Pseudo-Paradoxes & Fallacy Controls (`01_CORPUS/rejected_candidates.jsonl`)",
        "",
        "| Control ID | Proposed Title | Rejection Category | Falsification Receipt | Formal Refutation Summary |",
        "|---|---|---|---|---|",
    ])
    for rej in rejected:
        lines.append(
            f"| `{rej.candidate_id}` | **{rej.proposed_name}** | {rej.rejection_category} | `{rej.falsification_receipt}` | {rej.formal_refutation} |"
        )

    cm1 = m1["confusion_matrix"]
    cm2 = m2["confusion_matrix"]
    cm3 = m3["confusion_matrix"]

    lines.extend([
        "",
        "---",
        "",
        "## Part IV — Independent Equivalence Validation & Ground-Truth Audit",
        "",
        "In Phase 1.1, a `0.0000%` false-equivalence collision rate was reported on 595 pairs using exact `fingerprint_hash` equality. Auditing that comparator against ground-truth isomorphisms proved that `v0.1` predicted **zero** positive equivalences (`0/595`), achieving zero false positives solely through `0.00%` recall.",
        "",
        "In Sprint 2, record-level reproducibility hashing (`fingerprint_hash`) was decoupled from structural mechanism equivalence (`mechanism_hash`), and evaluated across $\\binom{65}{2} = 2,080$ pairs against a 100-pair literature-grounded benchmark (18 positive structural isomorphisms and 82 intra-domain / theorem-vs-antinomy hard negatives):",
        "",
        "| Comparator Model | Equiv Pairs (of 2,080) | TP | FP | TN | FN | Precision | Recall | F1 Score |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|",
        f"| **Model 1: `v0.1` Exact Fingerprint Hash** | 0 | {cm1['true_positives']} | {cm1['false_positives']} | {cm1['true_negatives']} | {cm1['false_negatives']} | {m1['metrics']['precision_pct']} | {m1['metrics']['recall_pct']} | **{m1['metrics']['f1_score']:.4f}** |",
        f"| **Model 2: Coarse Primary-Archetype Grouping** | 100 | {cm2['true_positives']} | {cm2['false_positives']} | {cm2['true_negatives']} | {cm2['false_negatives']} | {m2['metrics']['precision_pct']} | {m2['metrics']['recall_pct']} | **{m2['metrics']['f1_score']:.4f}** |",
        f"| **Model 3: `v0.2` Structural Mechanism Classifier** | **17** | **{cm3['true_positives']}** | **{cm3['false_positives']}** | **{cm3['true_negatives']}** | **{cm3['false_negatives']}** | **{m3['metrics']['precision_pct']}** | **{m3['metrics']['recall_pct']}** | **{m3['metrics']['f1_score']:.4f}** |",
        "",
        "### Documented Boundary Errors Preserved for Phase 4 Formalization",
        "- **False Positive (`1`):** `DPA-PHI-000005 <-> DPA-PHI-000067` (*Ship of Theseus* vs *Teletransportation*). Both share `DIACHRONIC_CONTINUITY_FISSION`, but material part-reassembly differs from non-material psychological replication.",
        "- **False Negatives (`2`):** `DPA-MAT-000002 <-> DPA-LOG-000014` (*Russell* vs *Grelling–Nelson*, split across Ramsey's set-vs-semantic boundary) and `DPA-MAT-000028 <-> DPA-MAT-000029` (*Cantor* vs *Burali-Forti*, split across cardinal power-set vs ordinal well-ordering prior to von Neumann's Limitation of Size).",
        "",
        "---",
        "",
        "## Part V — Methodological Boundary on Minimal-Basis Claims",
        "",
        "All 65 structural fingerprints, premise-rule dependency DAGs, topological invariants, and external algebraic staging notes are preserved in `03_ANALYSIS/`. Per Governance Constraint 5, **no universal minimal conflict basis is asserted at $N = 65$**. Reduction hypotheses (Phase 5) remain gated behind completion of the full 100-entry foundational corpus so that mathematical formalisms emerge strictly from audited historical and logical evidence.",
        "",
        "---",
        "*DAXDA Paradox Atlas — Project ID: DPA-001 — Nicole Bess, Research Owner.*",
    ])

    out_path = base_dir / "06_PUBLICATION" / "volume_02" / "DPA_VOLUME_02_CORPUS_EXPANSION.md"
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Generated Volume II monograph ({len(lines)} lines) at {out_path}")


if __name__ == "__main__":
    generate_volume_02(BASE_DIR)
