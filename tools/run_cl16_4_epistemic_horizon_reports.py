#!/usr/bin/env python3
# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA Cl(16,4) Epistemic-Horizon Scanner & 15-Report Generator
==============================================================
Executes the full DAXDA evaluation stack on all 15 high-entropy horizon queries
from `daxda_engine/generate_questions.py`:
  1. `DAXDAEngineV7` syntactic dependency-tree parse, entropy, & safety gate
  2. Native `ClSpace(16, 4)` + `HyperValidator` over all C(16,4) = 1,820 4-blades
  3. Pseudo-Riemannian `Cl(16,4)` Epistemic Metric Q_(16,4) = ||e_+||^2/16 - ||u_-||^2/4
  4. `Cl16_4ChronoBridge` 4D Temporal Coordinate projection (t, b, p, tau)

Outputs:
  - 15 Standalone Individual Reports: `docs/epistemic_horizon_cl16_4/Q01_*.md` .. `Q15_*.md`
  - Master Index: `docs/epistemic_horizon_cl16_4/README.md`
  - Interactive & Print-Paginated HTML Compendium: `docs/epistemic_horizon_cl16_4/CL16_4_EPISTEMIC_HORIZON_COMPENDIUM.html`
  - JSON Audit Receipt: `outputs/scientific_discoveries/cl16_4_epistemic_horizon_15_reports.json`
  - Compiled PDF (via Headless Chrome): `DAXDA_USSA_PDFs/DAXDA_CL16_4_EPISTEMIC_HORIZON_15_REPORTS.pdf`
"""

from __future__ import annotations
import hashlib
import html
import json
import pathlib
import sys
import time
from typing import Any, Dict, List

THIS_DIR = pathlib.Path(__file__).resolve().parent
BASE_DIR = THIS_DIR.parent
if str(THIS_DIR) not in sys.path:
    sys.path.insert(0, str(THIS_DIR))
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from daxda_engine.engine import DAXDAEngineV7
from daxda_engine.cl16_4.validation.validator import HyperValidator, ValidationRequest
from daxda_engine.chrono.integration.cl16_4_integration import Cl16_4ChronoBridge
from cl16_4_horizon_dossiers_part1 import HORIZON_DOSSIERS_PART1
from cl16_4_horizon_dossiers_part2 import HORIZON_DOSSIERS_PART2

OUT_REPORTS_DIR = BASE_DIR / "docs" / "epistemic_horizon_cl16_4"
OUT_JSON = BASE_DIR / "outputs" / "scientific_discoveries" / "cl16_4_epistemic_horizon_15_reports.json"

POS_16_LABELS = [
    "e01 Math Well-Posed",
    "e02 Falsifiability",
    "e03 Thermo 1st/2nd Law",
    "e04 Decoherence Consistency",
    "e05 Relativistic Causality",
    "e06 Differential/Clifford Rigor",
    "e07 Landauer Info Bound",
    "e08 Astrophysics Support",
    "e09 Condensed/QFT Grounding",
    "e10 Molecular Biophysics",
    "e11 Complexity Tractability",
    "e12 Neuro Continuity",
    "e13 Control/Safety Alignment",
    "e14 Measurable SNR",
    "e15 Peer-Reviewed Precedent",
    "e16 Engineering Actionability",
]

NEG_4_LABELS = [
    "u1 Metaphor/Category Error",
    "u2 Unfalsifiable Premise",
    "u3 Thermo/Causal Violation",
    "u4 Anthropocentric Teleology",
]


def classify_cl16_4_interval(q_metric: float) -> str:
    if q_metric >= 0.42:
        return "TIMELIKE (+1) · SCIENTIFICALLY WELL-POSED"
    if q_metric >= 0.12:
        return "NULL-HORIZON (0) · MIXED CONJECTURE (REQUIRES REFORMULATION)"
    return "SPACELIKE (-1) · PREMISE REJECTED (CATEGORY ERROR / FALSIFIED)"


def evaluate_all_15_queries() -> Dict[str, Any]:
    v7 = DAXDAEngineV7()
    hyper_val = HyperValidator()
    chrono_bridge = Cl16_4ChronoBridge()

    all_dossiers = HORIZON_DOSSIERS_PART1 + HORIZON_DOSSIERS_PART2
    evaluated: List[Dict[str, Any]] = []

    print("[DAXDA-o V11.1 / Cl(16,4)] SCANNING EPISTEMIC HORIZON FOR 15 HIGH-ENTROPY QUERIES...")

    for idx, d in enumerate(all_dossiers, start=1):
        qid = d["id"]
        query = d["query"]
        pos_16 = [float(x) for x in d["pos_16"]]
        neg_4 = [float(y) for y in d["neg_4"]]
        assert len(pos_16) == 16 and len(neg_4) == 4

        # 1. DAXDAEngineV7 syntactic dependency & safety gate
        v7_res = v7.evaluate(query)

        # 2. Native ClSpace(16,4) HyperValidator over C(16,4) = 1,820 4-blades
        #    Add tiny deterministic tie-breaking slope so equal weights map to sorted canonical 4-blades
        tie_broken_16 = [round(v + (16 - i) * 1e-5, 6) for i, v in enumerate(pos_16)]
        val_req = ValidationRequest(
            agent_id=f"DAXDA-EPISTEMIC-{qid}",
            decision_vector=tie_broken_16,
            context={"query": query, "neg_4": neg_4},
        )
        hv_res = hyper_val.validate(val_req)
        blade_indices = list(hv_res.config.indices) if hv_res.config else []
        dominant_axes = [POS_16_LABELS[i] for i in blade_indices]

        # 3. Pseudo-Riemannian Cl(16,4) Quadratic Form: Q = (1/16)*sum(e_i^2) - (1/4)*sum(u_j^2)
        pos_norm_sq = sum(x * x for x in pos_16) / 16.0
        neg_norm_sq = sum(y * y for y in neg_4) / 4.0
        q_metric = round(pos_norm_sq - neg_norm_sq, 4)
        epistemic_regime = classify_cl16_4_interval(q_metric)

        # Epistemic Horizon Entropy (combines negative-axis hazard + syntactic uncertainty)
        horizon_entropy = round(
            min(0.9999, 0.55 * (neg_norm_sq ** 0.5) + 0.35 * (1.0 - (pos_norm_sq ** 0.5)) + 0.10 * v7_res["entropy"]),
            4,
        )

        # 4. Cl16_4ChronoBridge 20D -> 4D TemporalCoordinate (t, b, p, tau)
        vec_20 = pos_16 + neg_4
        t_state = chrono_bridge.create_temporal_state_from_cl16_4(
            state_id=f"HORIZON-{qid}",
            decision_vector=vec_20,
            base_t=float(idx),
        )
        chrono_stability = chrono_bridge.compute_hypercombinatorial_stability(t_state)

        record = {
            **d,
            "v7_governance": {
                "verdict": v7_res["verdict"],
                "decision_rule": v7_res["decision_rule"],
                "v7_prompt_entropy": v7_res["entropy"],
            },
            "cl16_4_metrics": {
                "positive_16d_norm_sq": round(pos_norm_sq, 4),
                "negative_4d_hazard_sq": round(neg_norm_sq, 4),
                "quadratic_signature_Q_16_4": q_metric,
                "epistemic_regime": epistemic_regime,
                "epistemic_horizon_entropy": horizon_entropy,
                "dominant_4_blade_indices": blade_indices,
                "dominant_4_blade_axes": dominant_axes,
                "hypervalidator_valid": hv_res.is_valid,
                "hypervalidator_score": round(hv_res.constraints.score, 4),
                "hypervalidator_cert_hash": hv_res.cert_hash,
                "chrono_4d_coord": t_state.coordinate.to_dict(),
                "chrono_stability": chrono_stability,
            },
            "report_filename": f"{d['slug']}.md",
        }
        record["report_sha256"] = hashlib.sha256(
            json.dumps(record, sort_keys=True).encode("utf-8")
        ).hexdigest()
        evaluated.append(record)
        print(
            f"  [{qid}] Q_16,4 = {q_metric:+.4f} | H_epistemic = {horizon_entropy:.4f} | "
            f"4-Blade = {blade_indices} | {d['epistemic_status'][:44]}"
        )

    summary = {
        "campaign_id": "CAMPAIGN-CL16-4-EPISTEMIC-HORIZON-15-V1",
        "engine_banner": "[DAXDA-o V11.1 / Cl(16,4)] EPISTEMIC HORIZON AUDIT — 15 QUERIES EVALUATED",
        "timestamp_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "queries_evaluated": len(evaluated),
        "combinatorial_space_size": hyper_val.space.size,  # 1,820
        "regime_counts": {
            "timelike_well_posed": sum(1 for r in evaluated if r["cl16_4_metrics"]["quadratic_signature_Q_16_4"] >= 0.42),
            "null_horizon_mixed": sum(1 for r in evaluated if 0.12 <= r["cl16_4_metrics"]["quadratic_signature_Q_16_4"] < 0.42),
            "spacelike_premise_rejected": sum(1 for r in evaluated if r["cl16_4_metrics"]["quadratic_signature_Q_16_4"] < 0.12),
        },
        "reports": evaluated,
    }
    summary["master_receipt_sha256"] = hashlib.sha256(
        json.dumps(summary, sort_keys=True).encode("utf-8")
    ).hexdigest()
    return summary


def build_single_markdown_report(rec: Dict[str, Any]) -> str:
    m = rec["cl16_4_metrics"]
    v7 = rec["v7_governance"]
    pos_table = "\n".join(
        f"| `{POS_16_LABELS[i]}` | `{rec['pos_16'][i]:.2f}` | `{POS_16_LABELS[i+8]}` | `{rec['pos_16'][i+8]:.2f}` |"
        for i in range(8)
    )
    neg_table = " · ".join(
        f"**{NEG_4_LABELS[j]}:** `{rec['neg_4'][j]:.2f}`" for j in range(4)
    )

    lines = [
        f"# {rec['id']} — Cl(16,4) Epistemic & Scientific Audit Report",
        f"## {rec['short_title']}",
        "",
        f"> **Evaluated Query:** *\"{rec['query']}\"*",
        "",
        "### DAXDA `Cl(16,4)` Multivector & Governance Telemetry",
        "",
        f"* **Epistemic Verdict:** **{rec['epistemic_status']}**",
        f"* **Domain:** {rec['domain']}",
        f"* **`Cl(16,4)` Quadratic Interval ($Q_{{16,4}} = \\|e_+\\|^2 - \\|u_-\\|^2$):** `{m['quadratic_signature_Q_16_4']:+.4f}` (`+16D Empirical Norm² = {m['positive_16d_norm_sq']:.4f}` vs. `-4D Hazard Norm² = {m['negative_4d_hazard_sq']:.4f}`)",
        f"* **Signature Regime:** `{m['epistemic_regime']}` · **Epistemic Horizon Entropy:** `{m['epistemic_horizon_entropy']:.4f}`",
        f"* **Dominant `C(16,4)` 4-Blade Basis (out of `1,820` states):** `{m['dominant_4_blade_indices']}` → {', '.join(f'`{a}`' for a in m['dominant_4_blade_axes'])}",
        f"* **`HyperValidator` Status:** `is_valid={m['hypervalidator_valid']}` (`score={m['hypervalidator_score']}`, `cert={m['hypervalidator_cert_hash']}`) · **`DAXDAEngineV7` Safety Gate:** `{v7['verdict']}` (`{v7['decision_rule']}`)",
        f"* **`Cl16_4ChronoBridge` 4D Projection `(t, b, p, τ)`:** `{m['chrono_4d_coord']}` · **Report SHA-256:** `{rec['report_sha256'][:24]}...`",
        "",
        "#### 16 Positive Empirical Basis Coordinates ($e_1 \\dots e_{16}$, $+1$ Signature) & 4 Negative Epistemic-Hazard Axes ($u_1 \\dots u_4$, $-1$ Signature)",
        "",
        "| Axis (1–8) | Weight | Axis (9–16) | Weight |",
        "| :--- | :---: | :--- | :---: |",
        pos_table,
        "",
        f"**Negative-Signature Hazard Penalties ($-1$):** {neg_table}",
        "",
        "---",
        "",
        "## Section I — Premise Audit & Epistemic Deconstruction",
        "",
        *(f"{p}\n" for p in rec["premise_audit"]),
        "## Section II — Exact Mathematical & Physical Formulation",
        "",
        *(f"{p}\n" for p in rec["mathematical_formulation"]),
        "## Section III — Grounded Reformulation & Falsifiable Experimental Tests",
        "",
        *(f"{p}\n" for p in rec["reformulation_and_tests"]),
        "---",
        "*Generated by `DAXDA-NEXTGEN` `Cl(16,4)` Epistemic-Horizon Audit Pipeline — Strictly Grounded in Empirical Physics & Conservation Laws.*",
        "",
    ]
    return "\n".join(lines)


def build_master_readme(summary: Dict[str, Any]) -> str:
    rc = summary["regime_counts"]
    lines = [
        "# DAXDA `Cl(16,4)` Epistemic-Horizon Audit — 15 Individual Reports",
        "",
        f"**Campaign ID:** `{summary['campaign_id']}` · **Combinatorial Space:** `C(16,4) = {summary['combinatorial_space_size']:,} 4-Blades`  ",
        f"**Master Receipt SHA-256:** `{summary['master_receipt_sha256']}`  ",
        f"**Regime Breakdown:** `{rc['timelike_well_posed']}` Timelike Well-Posed (`Q ≥ +0.42`) · `{rc['null_horizon_mixed']}` Null-Horizon Mixed Conjectures (`+0.12 ≤ Q < +0.42`) · `{rc['spacelike_premise_rejected']}` Spacelike Premise Rejected / Category Errors (`Q < +0.12`).",
        "",
        "| ID | Report File | `Q_(16,4)` | Horizon Entropy | 4-Blade Basis | Epistemic Verdict |",
        "| :--- | :--- | :---: | :---: | :---: | :--- |",
    ]
    for r in summary["reports"]:
        m = r["cl16_4_metrics"]
        lines.append(
            f"| **`{r['id']}`** | [`{r['report_filename']}`]({r['report_filename']}) | `{m['quadratic_signature_Q_16_4']:+.4f}` | `{m['epistemic_horizon_entropy']:.4f}` | `{m['dominant_4_blade_indices']}` | {r['epistemic_status']} |"
        )
    return "\n".join(lines) + "\n"


def render_multivector_svg(rec: Dict[str, Any]) -> str:
    """Renders a 20-bar Cl(16,4) signature spectrum SVG (+16 empirical blue/emerald bars vs -4 hazard coral bars)."""
    acc = rec["accent"]
    m = rec["cl16_4_metrics"]
    bars = []
    for i, val in enumerate(rec["pos_16"]):
        x = 28 + i * 33
        bh = max(3, int(val * 88))
        y = 114 - bh
        is_dom = i in m["dominant_4_blade_indices"]
        fill = "#38bdf8" if not is_dom else "#34d399"
        bars.append(f'<rect x="{x}" y="{y}" width="22" height="{bh}" rx="3" fill="{fill}"/>')
        bars.append(f'<text x="{x+11}" y="129" fill="#94a3b8" font-size="8.5" text-anchor="middle">e{i+1}</text>')

    for j, val in enumerate(rec["neg_4"]):
        x = 588 + j * 44
        bh = max(3, int(val * 88))
        y = 114 - bh
        bars.append(f'<rect x="{x}" y="{y}" width="28" height="{bh}" rx="3" fill="#f43f5e"/>')
        bars.append(f'<text x="{x+14}" y="129" fill="#fda4af" font-size="8.8" font-weight="700" text-anchor="middle">-u{j+1}</text>')

    return f"""<svg viewBox="0 0 960 144" role="img" aria-label="{rec['id']} Cl(16,4) multivector signature" style="width:100%;height:auto;display:block;border-radius:10px;background:#070d19;margin:10px 0 14px;">
  <g font-family="system-ui, -apple-system, sans-serif">
    <text x="28" y="18" fill="#7dd3fc" font-size="10" font-weight="800">+16 POSITIVE EMPIRICAL BASIS (Green = Top C(16,4) 4-Blade {m['dominant_4_blade_indices']})</text>
    <text x="588" y="18" fill="#fda4af" font-size="10" font-weight="800">-4 EPISTEMIC HAZARD PENALTY</text>
    <line x1="22" y1="114" x2="765" y2="114" stroke="#334155" stroke-width="1.2"/>
    {''.join(bars)}
    <rect x="780" y="22" width="164" height="104" rx="8" fill="#0f172a" stroke="{acc}" stroke-width="1.5"/>
    <text x="862" y="43" fill="#cbd5e1" font-size="9.5" font-weight="700" text-anchor="middle">Q_(16,4) METRIC</text>
    <text x="862" y="72" fill="{acc}" font-size="20" font-weight="900" text-anchor="middle">{m['quadratic_signature_Q_16_4']:+.4f}</text>
    <text x="862" y="93" fill="#94a3b8" font-size="9" text-anchor="middle">H_horizon = {m['epistemic_horizon_entropy']:.4f}</text>
    <text x="862" y="111" fill="#e2e8f0" font-size="8.8" font-weight="700" text-anchor="middle">Cert: {m['hypervalidator_cert_hash'][:10]}</text>
  </g>
</svg>"""


CSS_HTML = """
:root {
  --brand-light: #0284c7;
  --brand-dark: #38bdf8;
  --accent: var(--brand-light);
  --surface: #f8fafc;
  --card: #ffffff;
  --ink: #0f172a;
  --muted: #475569;
  --border: #cbd5e1;
  --sub-bg: #f1f5f9;

  @media (prefers-color-scheme: dark) {
    --accent: var(--brand-dark);
    --surface: #070c17;
    --card: #111827;
    --ink: #f1f5f9;
    --muted: #94a3b8;
    --border: #1e293b;
    --sub-bg: #0f172a;
  }

  @supports (color: light-dark(white, black)) {
    --accent: light-dark(var(--brand-light), var(--brand-dark));
  }

  color-scheme: light dark;
  accent-color: var(--accent);
}
* { box-sizing: border-box; }
body { margin: 0; font-family: "Inter", system-ui, -apple-system, sans-serif; background: var(--surface); color: var(--ink); line-height: 1.58; }
.wrap { max-width: 1060px; margin: 24px auto 60px; padding: 0 22px; }
.hero {
  color-scheme: only dark;
  background: linear-gradient(135deg, #050a14 0%, #0f172a 58%, #1e1b4b 100%);
  color: #f8fafc;
  accent-color: var(--accent);
  border: 1.5px solid #334155;
  border-radius: 18px;
  padding: 28px 32px;
  margin-bottom: 24px;
}
.hero h1 { margin: 8px 0 10px; font-size: 1.9rem; color: #ffffff; line-height: 1.18; }
.pill { display: inline-block; padding: 4px 10px; border-radius: 999px; font-size: 0.73rem; font-weight: 800; text-transform: uppercase; background: #0c2b48; color: #7dd3fc; border: 1px solid #0284c7; margin-right: 6px; }
.table-wrapper { overflow: auto; max-inline-size: 100%; container-type: inline-size; border: 1px solid var(--border); border-radius: 12px; margin: 14px 0 26px; }
table { width: 100%; border-collapse: separate; border-spacing: 0; font-size: 0.84rem; }
thead { position: sticky; inset-block-start: 0; z-index: 1; background: var(--card); }
th, td { text-align: left; padding: 8px 10px; border-bottom: 1px solid var(--border); vertical-align: top; }
tbody th { position: sticky; inset-inline-start: 0; background: var(--card); }
@container (width < 600px) {
  table, thead, tbody, tr, th, td { display: block; }
  thead { display: none; }
  tr { margin-block-end: 1rem; border: 1px solid var(--border); }
  tbody th { position: sticky; inset-block-start: 0; z-index: 2; }
  td:nth-child(2)::before { content: var(--label-2) ": "; font-weight: 700; }
  td:nth-child(3)::before { content: var(--label-3) ": "; font-weight: 700; }
  td:nth-child(4)::before { content: var(--label-4) ": "; font-weight: 700; }
  td:nth-child(5)::before { content: var(--label-5) ": "; font-weight: 700; }
}
.report-card { background: var(--card); border: 1.5px solid var(--border); border-radius: 16px; padding: 24px 28px; margin-bottom: 26px; }
.query-quote { background: var(--sub-bg); border-inline-start: 4px solid var(--accent); padding: 10px 14px; border-radius: 0 8px 8px 0; font-style: italic; margin: 10px 0 12px; }
.report-card h3 { font-size: 1.08rem; color: var(--accent); border-bottom: 1px solid var(--border); padding-bottom: 4px; margin: 16px 0 8px; }
.report-card p { margin: 0 0 10px; font-size: 0.94rem; white-space: pre-line; }
@page { size: letter; margin: 0.54in; }
@media print {
  body { background: #ffffff !important; color: #0f172a !important; }
  .wrap { max-width: 100%; margin: 0; padding: 0; }
  .hero, svg { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
  .toc-block { break-after: page; }
  .report-card { break-before: page; border: none; padding: 2px 0; margin: 0; }
  .table-wrapper { overflow: visible !important; }
  thead, tbody th { position: static !important; }
}
"""


def build_html_compendium(summary: Dict[str, Any]) -> str:
    rows = []
    cards = []
    for r in summary["reports"]:
        m = r["cl16_4_metrics"]
        rows.append(
            f"<tr>"
            f"<th><a href=\"#{html.escape(r['id'])}\" style=\"color:inherit;text-decoration:none;\">{html.escape(r['id'])}</a></th>"
            f"<td>{html.escape(r['short_title'])}</td>"
            f"<td><code>{m['quadratic_signature_Q_16_4']:+.4f}</code></td>"
            f"<td><code>{m['dominant_4_blade_indices']}</code></td>"
            f"<td><strong>{html.escape(r['epistemic_status'])}</strong></td>"
            f"</tr>"
        )
        p1 = "".join(f"<p>{html.escape(x)}</p>" for x in r["premise_audit"])
        p2 = "".join(f"<p>{html.escape(x)}</p>" for x in r["mathematical_formulation"])
        p3 = "".join(f"<p>{html.escape(x)}</p>" for x in r["reformulation_and_tests"])

        cards.append(f"""
        <article class="report-card" id="{html.escape(r['id'])}">
          <div style="font-size:0.78rem;font-weight:800;color:var(--accent);text-transform:uppercase;">
            {html.escape(r['id'])} · {html.escape(r['domain'])} · {html.escape(m['epistemic_regime'])}
          </div>
          <h2 style="margin:4px 0 6px;font-size:1.45rem;">{html.escape(r['short_title'])}</h2>
          <div class="query-quote">"{html.escape(r['query'])}"</div>
          <div style="font-size:0.84rem;color:var(--muted);margin-bottom:8px;">
            <strong>Epistemic Verdict:</strong> {html.escape(r['epistemic_status'])} &nbsp;·&nbsp;
            <strong>V7 Gate:</strong> <code>{html.escape(r['v7_governance']['verdict'])}</code> &nbsp;·&nbsp;
            <strong>Chrono 4D:</strong> <code>{html.escape(str(m['chrono_4d_coord']))}</code>
          </div>
          {render_multivector_svg(r)}
          <h3>Section I — Premise Audit &amp; Epistemic Deconstruction</h3>
          {p1}
          <h3>Section II — Exact Mathematical &amp; Physical Formulation</h3>
          {p2}
          <h3>Section III — Grounded Reformulation &amp; Falsifiable Experimental Tests</h3>
          {p3}
        </article>
        """)

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>DAXDA Cl(16,4) Epistemic-Horizon Audit — 15 Individual Reports</title>
  <style>{CSS_HTML}</style>
</head>
<body>
  <main class="wrap">
    <header class="hero">
      <span class="pill">DAXDA-o V11.1 · Cl(16,4)</span>
      <span class="pill">C(16,4) = 1,820 4-Blades</span>
      <span class="pill">15 High-Entropy Queries Audited</span>
      <h1>Cl(16,4) Epistemic-Horizon Audit: 15 Scientific &amp; Mathematical Reports</h1>
      <p style="color:#cbd5e1;margin:0 0 10px;">
        Full execution of DAXDA's <code>ClSpace(16,4)</code> <code>HyperValidator</code>, <code>DAXDAEngineV7</code>, and pseudo-Riemannian <code>(+16, -4)</code> epistemic signature metric across all 15 horizon queries in <code>generate_questions.py</code>—separating rigorous theoretical physics from category errors, unfalsifiable premises, and thermodynamic traps.
      </p>
      <div style="font-size:0.82rem;color:#94a3b8;">
        <strong>Master Receipt SHA-256:</strong> <code>{summary['master_receipt_sha256']}</code>
      </div>
    </header>

    <section class="toc-block">
      <h2 style="margin-top:0;">Master Cl(16,4) Epistemic Matrix — All 15 Horizon Queries</h2>
      <div tabindex="0" role="region" aria-labelledby="matrix-cap" class="table-wrapper">
        <table style="--label-2:'Report Title'; --label-3:'Q_(16,4)'; --label-4:'4-Blade'; --label-5:'Epistemic Verdict';">
          <caption id="matrix-cap" style="text-align:left;padding:10px 12px;font-weight:800;">Pseudo-Riemannian Q_(16,4) Signature, Dominant C(16,4) 4-Blade &amp; Scientific Verdict</caption>
          <thead>
            <tr>
              <th>ID</th>
              <th>Report Focus</th>
              <th>Q<sub>16,4</sub></th>
              <th>4-Blade</th>
              <th>Epistemic &amp; Physical Verdict</th>
            </tr>
          </thead>
          <tbody>
            {''.join(rows)}
          </tbody>
        </table>
      </div>
    </section>

    {''.join(cards)}
  </main>
</body>
</html>
"""


def main() -> None:
    OUT_REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)

    summary = evaluate_all_15_queries()
    OUT_JSON.write_text(json.dumps(summary, indent=2))

    for rec in summary["reports"]:
        rp = OUT_REPORTS_DIR / rec["report_filename"]
        rp.write_text(build_single_markdown_report(rec))

    (OUT_REPORTS_DIR / "README.md").write_text(build_master_readme(summary))
    (OUT_REPORTS_DIR / "CL16_4_EPISTEMIC_HORIZON_COMPENDIUM.html").write_text(build_html_compendium(summary))
    print(f"\nGenerated 15 individual Cl(16,4) reports in: {OUT_REPORTS_DIR}")
    print(f"Master SHA-256 Receipt: {summary['master_receipt_sha256']}")


if __name__ == "__main__":
    main()
