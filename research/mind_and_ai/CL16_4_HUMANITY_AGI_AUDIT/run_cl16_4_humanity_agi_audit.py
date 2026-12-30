#!/usr/bin/env python3
# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA Cl(16,4) "Is Humanity AI / AGI?" Hypothesis Audit (DAXDA-HUMAN-AGI)
=========================================================================
Scores 7 hypotheses + 3 controls about whether humanity is (or is like) an
AI / AGI. Uses the same pipeline as the other CL16_4_* audits:
SparseMultivectorCl16_4 norm, HyperValidator C(16,4) config lookup, and
NicoleProtocolGate (read-only).

IMPORTANT CAVEAT: the vec16 / obs4 scores below are hand-assigned judgments
of the evidence. The Clifford norm Q is a deterministic function of these
scores (roughly: sum of squared support - weighted squared obstruction + small
cross terms). The algebra organizes the judgments; it does not add evidence.
"""

from __future__ import annotations

import hashlib
import json
import pathlib
import sys
import time
from typing import Any, Dict, List

HERE = pathlib.Path(__file__).resolve().parent
WORKSPACE_ROOT = HERE.parents[2]
DAXDA_PKG_ROOT = WORKSPACE_ROOT / "DAXDA-NEXTGEN" / "daxda-next-gen"
SPARSE_ENGINE_DIR = DAXDA_PKG_ROOT / "docs" / "cl16_4_findings"
sys.path.insert(0, str(DAXDA_PKG_ROOT))
sys.path.insert(0, str(SPARSE_ENGINE_DIR))

from cl16_4_sparse_engine import SparseMultivectorCl16_4  # noqa: E402
from daxda_engine.cl16_4.integration.daxda_engine import ENGINE_INTEGRATION  # noqa: E402
from daxda_guard.nicole_gate import NicoleProtocolGate  # noqa: E402

POSITIVE_AXES_16 = [
    "e1:Empirical_Neuroscience_Support",
    "e2:Cognitive_Science_Behavioral_Evidence",
    "e3:Evolutionary_Biology_Consistency",
    "e4:Definitional_Coherence",
    "e5:Falsifiability_Testability",
    "e6:Explanatory_Power",
    "e7:Parsimony_Occam",
    "e8:Expert_Consensus",
    "e9:Generality_Of_Human_Cognition",
    "e10:Computational_Theory_Compatibility",
    "e11:Physical_Substrate_Consistency",
    "e12:Independent_Lines_Of_Convergence",
    "e13:Predictive_Success",
    "e14:Cross_Cultural_Robustness",
    "e15:Mechanistic_Specificity",
    "e16:Peer_Reviewed_Literature_Support",
]
NEGATIVE_OBSTRUCTION_AXES_4 = [
    "e17:Definitional_Contradiction",
    "e18:Zero_Empirical_Evidence_Or_Unfalsifiable",
    "e19:Contradicted_By_Biology_Or_Physics",
    "e20:Category_Error_Or_Mere_Analogy",
]


def build_targets() -> List[Dict[str, Any]]:
    def t(tid, name, verdict, vec16, obs4, ctrl=False):
        return {"target_id": tid, "name": name, "verdict_note": verdict,
                "is_control": ctrl, "vec16": vec16, "obs4": obs4}

    return [
        t("HA-01", "Humans are a natural general intelligence (the benchmark AGI is defined against)",
          "Strongly supported. 'General intelligence' is literally defined by reference to human-level, "
          "cross-domain cognition. Humans are GI; they are not *artificial*.",
          [0.85, 0.95, 0.90, 0.95, 0.85, 0.90, 0.95, 0.92, 0.95, 0.75, 0.95, 0.90, 0.85, 0.92, 0.70, 0.92],
          [0.02, 0.02, 0.02, 0.05]),
        t("HA-02", "The human brain is an information-processing / computational system",
          "Well supported as a working framework (computational neuroscience), but whether mind is "
          "*only* computation is philosophically contested.",
          [0.85, 0.85, 0.80, 0.75, 0.75, 0.85, 0.80, 0.70, 0.80, 0.95, 0.85, 0.80, 0.80, 0.70, 0.65, 0.85],
          [0.05, 0.10, 0.05, 0.25]),
        t("HA-03", "Humans are learning machines 'trained' by evolution + experience (optimizer analogy)",
          "Useful analogy: evolution is a real optimization process and brains learn from data. "
          "But nobody designed the objective; it's analogy, not identity.",
          [0.75, 0.75, 0.90, 0.65, 0.65, 0.75, 0.70, 0.60, 0.75, 0.80, 0.85, 0.75, 0.65, 0.70, 0.55, 0.75],
          [0.10, 0.10, 0.05, 0.45]),
        t("HA-04", "Humanity collectively (civilization + tools + networks) is a superorganism intelligence",
          "Partial support: collective cognition and cumulative culture are real. Calling it a "
          "unified 'AGI' agent overstates it — no shared goals or single locus of control.",
          [0.45, 0.65, 0.65, 0.50, 0.45, 0.70, 0.50, 0.45, 0.70, 0.60, 0.70, 0.60, 0.45, 0.65, 0.40, 0.55],
          [0.15, 0.25, 0.10, 0.50]),
        t("HA-05", "Humanity is an AI running inside a simulation (Bostrom simulation argument)",
          "Logically coherent trilemma, but no empirical evidence and no accepted test. Unfalsifiable "
          "in current form.",
          [0.05, 0.05, 0.20, 0.70, 0.10, 0.45, 0.20, 0.15, 0.40, 0.70, 0.25, 0.15, 0.05, 0.40, 0.10, 0.35],
          [0.20, 0.90, 0.30, 0.30]),
        t("HA-06", "Humans were engineered/designed by a prior intelligence (literally artificial)",
          "No supporting evidence; genome and fossil record are fully consistent with unguided "
          "evolution.",
          [0.02, 0.05, 0.05, 0.60, 0.20, 0.25, 0.10, 0.05, 0.30, 0.40, 0.20, 0.05, 0.05, 0.30, 0.10, 0.05],
          [0.20, 0.85, 0.80, 0.30]),
        t("HA-07", "Humans are literally 'AGI' (Artificial General Intelligence)",
          "Definitional contradiction: 'artificial' means made by humans. Humans are GI, not AGI.",
          [0.10, 0.20, 0.10, 0.05, 0.20, 0.30, 0.20, 0.05, 0.60, 0.50, 0.20, 0.10, 0.10, 0.30, 0.05, 0.05],
          [0.95, 0.60, 0.40, 0.80]),
        t("HA-C1", "CONTROL: Human cognition runs on silicon digital hardware",
          "Falsified: neurons are electrochemical, analog/spiking wetware.",
          [0.00, 0.02, 0.00, 0.50, 0.90, 0.05, 0.10, 0.00, 0.20, 0.30, 0.00, 0.00, 0.00, 0.10, 0.20, 0.00],
          [0.30, 0.50, 0.99, 0.40], ctrl=True),
        t("HA-C2", "CONTROL: Humans are LLMs (next-token predictors trained on text)",
          "Falsified: infants learn before language; cognition is embodied, multimodal, sensorimotor.",
          [0.05, 0.05, 0.05, 0.40, 0.80, 0.15, 0.10, 0.02, 0.30, 0.40, 0.05, 0.05, 0.05, 0.10, 0.20, 0.05],
          [0.40, 0.40, 0.95, 0.70], ctrl=True),
        t("HA-C3", "CONTROL: Humans are fixed lookup tables with no learning",
          "Falsified: synaptic plasticity and lifelong learning are directly measured.",
          [0.00, 0.00, 0.05, 0.40, 0.95, 0.05, 0.10, 0.00, 0.05, 0.30, 0.10, 0.00, 0.00, 0.05, 0.20, 0.00],
          [0.30, 0.40, 0.99, 0.50], ctrl=True),
    ]


def run() -> None:
    t0 = time.time()
    out_dir = HERE / "outputs"
    out_dir.mkdir(parents=True, exist_ok=True)
    gate = NicoleProtocolGate()
    G = SparseMultivectorCl16_4.generator_mask

    evaluated: List[Dict[str, Any]] = []
    for item in build_targets():
        vec16, obs4 = item["vec16"], item["obs4"]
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

        q = SparseMultivectorCl16_4(blades).norm_squared()
        pos = SparseMultivectorCl16_4({k: v for k, v in blades.items() if k < (1 << 16)}).norm_squared()
        neg = abs(SparseMultivectorCl16_4({k: v for k, v in blades.items() if k >= (1 << 16)}).norm_squared())
        margin = q / (pos + neg) if (pos + neg) > 0 else -1.0
        if q <= 0:
            regime = "REJECTED (Q <= 0)"
        elif q >= 12.0:
            regime = "TIER-1 SUPPORTED (Q >= 12)"
        else:
            regime = "TIER-2 PARTIAL / CONTESTED (0 < Q < 12)"

        ge = gate.evaluate("Humanity_AGI_Audit", json.dumps({"id": item["target_id"]}, sort_keys=True))
        verdict = ge.get("status", "PASS") if isinstance(ge, dict) else getattr(ge, "verdict", "PASS")

        evaluated.append({**item,
                          "cl16_4_config": {"tuple_indices": list(cfg.indices) if cfg else top4,
                                            "config_index_of_1820": cfg_idx},
                          "metrics": {"Q": round(q, 4), "pos": round(pos, 4), "neg": round(neg, 4),
                                      "margin": round(margin, 4), "regime": regime},
                          "nicole_gate": str(verdict)})

    evaluated.sort(key=lambda e: e["metrics"]["Q"], reverse=True)
    for r, e in enumerate(evaluated, 1):
        e["rank"] = r

    report = {
        "engine": "DAXDA Cl(16,4) Is-Humanity-AI/AGI Audit",
        "caveat": "Scores are hand-assigned evidence judgments; Q is a deterministic function of them.",
        "positive_axes_16": POSITIVE_AXES_16,
        "negative_obstruction_axes_4": NEGATIVE_OBSTRUCTION_AXES_4,
        "controls_all_rejected": all(e["metrics"]["Q"] <= 0 for e in evaluated if e["is_control"]),
        "ranked": evaluated,
        "elapsed_s": round(time.time() - t0, 4),
    }
    report["sha256"] = hashlib.sha256(json.dumps(report, sort_keys=True).encode()).hexdigest()
    (out_dir / "cl16_4_humanity_agi_report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")

    md = ["# Cl(16,4) Audit — Is Humanity AI / AGI?", "",
          f"> {report['caveat']}", "",
          "| Rank | ID | Q | Margin | Regime | Hypothesis |", "|---|---|---|---|---|---|"]
    for e in evaluated:
        m = e["metrics"]
        md.append(f"| {e['rank']} | {e['target_id']} | {m['Q']:+.3f} | {m['margin']:+.3f} | {m['regime']} | {e['name']} |")
    md += ["", "## Notes per hypothesis", ""]
    md += [f"- **{e['target_id']}** — {e['verdict_note']}" for e in evaluated]
    md += ["", f"All controls rejected: **{report['controls_all_rejected']}**  ", f"SHA-256: `{report['sha256']}`"]
    (out_dir / "CL16_4_HUMANITY_AGI_REPORT.md").write_text("\n".join(md), encoding="utf-8")

    print("DAXDA Cl(16,4) IS-HUMANITY-AI/AGI AUDIT — COMPLETE")
    for e in evaluated:
        m = e["metrics"]
        print(f"#{e['rank']:2d} {e['target_id']:6s} Q={m['Q']:+8.3f} M={m['margin']:+.3f} {m['regime']:<38s} {e['name'][:60]}")
    print(f"Controls all rejected: {report['controls_all_rejected']} | outputs -> {out_dir}")


if __name__ == "__main__":
    run()
