# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA Paradox Atlas (DPA) — Interactive Visualization Generator v0.2
====================================================================
Author: Nicole Bess
Project: DPA-001
Status: Sprint 2 Workstream E (Synchronizes 07_VISUALIZATION directly from 01_CORPUS & 03_ANALYSIS)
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


def update_visualization_html(base_dir: pathlib.Path):
    storage = DPAStorageEngine(base_dir)
    paradoxes = storage.load_paradoxes()
    sources = storage.load_sources()
    disputed = storage.load_disputed()
    rejected = storage.load_rejected()

    eq_report_path = base_dir / "03_ANALYSIS" / "equivalence_tests" / "sprint2_equivalence_validation_report.json"
    eq_report = json.loads(eq_report_path.read_text(encoding="utf-8"))
    cat_path = base_dir / "06_PUBLICATION" / "indexes" / "catalog_100_v0.2.json"
    catalog = json.loads(cat_path.read_text(encoding="utf-8"))

    sources_by_paradox = {}
    for s in sources:
        sources_by_paradox.setdefault(s.paradox_id, []).append(s)

    disc_names = {
        "LOG": "Mathematical & Formal Logic",
        "CMP": "Computation & Algorithmic Info",
        "MAT": "Pure Mathematics & Set Theory",
        "PHY": "Theoretical Physics & Foundations",
        "PHI": "Metaphysics & Epistemology",
        "PRB": "Probability & Statistics",
        "DEC": "Decision & Game Theory",
    }

    frontend_records = []
    for p in paradoxes:
        fp = generate_fingerprint(p)
        s_list = sources_by_paradox.get(p.paradox_id, [])
        src_str = "; ".join(f"{s.author} ({s.publication_date})" for s in s_list) if s_list else "Verified source"
        frontend_records.append({
            "id": p.paradox_id,
            "name": p.canonical_name,
            "disc": p.discipline,
            "discName": disc_names.get(p.discipline, p.discipline),
            "objectType": p.record_type,
            "regime": fp.consistency_regime,
            "topology": fp.topology_mode,
            "originator": f"{p.originator} ({p.first_documented})",
            "formulation": p.original_formulation,
            "formal": p.formal_representation,
            "conflict": p.conflict_signature,
            "archetype": p.archetypes.get("primary", ""),
            "status": p.verification.evidentiary_status,
            "source": src_str,
        })

    disputed_records = [d.to_dict() for d in disputed]
    rejected_records = [r.to_dict() for r in rejected]
    queued_candidates = [c for c in catalog if c["status"] not in ("Verified", "Disputed")]

    m3 = eq_report["ground_truth_benchmark_100_evaluation"]["model_3_v02_structural_mechanism"]
    m2 = eq_report["ground_truth_benchmark_100_evaluation"]["model_2_coarse_archetype"]
    m1 = eq_report["ground_truth_benchmark_100_evaluation"]["model_1_v01_exact_hash"]
    equiv_pairs = eq_report["full_2080_pair_corpus_summary"]["v02_predicted_equivalent_pairs"]

    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>DAXDA Paradox Atlas (DPA-001) — Sprint 2 Structural Explorer</title>
  <style>
    :root {{
      --bg: #0b0f19;
      --card-bg: #111827;
      --border: #1f293d;
      --accent: #38bdf8;
      --accent-glow: rgba(56, 189, 248, 0.15);
      --text: #f1f5f9;
      --text-muted: #94a3b8;
      --gold: #fbbf24;
      --green: #34d399;
      --red: #f87171;
      --purple: #c084fc;
      --font-mono: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      background-color: var(--bg);
      color: var(--text);
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      line-height: 1.5;
      padding-bottom: 60px;
    }}
    header {{
      background: linear-gradient(180deg, #131d33 0%, #0b0f19 100%);
      border-bottom: 1px solid var(--border);
      padding: 32px 40px;
    }}
    .header-content, main {{ max-width: 1440px; margin: 0 auto; }}
    main {{ margin-top: 32px; padding: 0 40px; }}
    .badge-bar {{ display: flex; gap: 10px; flex-wrap: wrap; margin-bottom: 12px; }}
    .badge {{
      display: inline-flex; align-items: center; padding: 3px 10px; border-radius: 9999px;
      font-size: 0.74rem; font-weight: 600; letter-spacing: 0.04em; text-transform: uppercase;
      font-family: var(--font-mono);
    }}
    .badge-primary {{ background: rgba(56, 189, 248, 0.15); color: var(--accent); border: 1px solid rgba(56, 189, 248, 0.3); }}
    .badge-gold {{ background: rgba(251, 191, 36, 0.15); color: var(--gold); border: 1px solid rgba(251, 191, 36, 0.3); }}
    .badge-green {{ background: rgba(52, 211, 153, 0.15); color: var(--green); border: 1px solid rgba(52, 211, 153, 0.3); }}
    .badge-purple {{ background: rgba(192, 132, 252, 0.15); color: var(--purple); border: 1px solid rgba(192, 132, 252, 0.3); }}
    .badge-red {{ background: rgba(248, 113, 113, 0.15); color: var(--red); border: 1px solid rgba(248, 113, 113, 0.3); }}
    h1 {{ font-size: 2.2rem; font-weight: 800; color: #ffffff; margin-bottom: 6px; }}
    .subtitle {{ color: var(--text-muted); font-size: 1.02rem; margin-bottom: 24px; }}
    .stats-grid {{
      display: grid; grid-template-columns: repeat(auto-fit, minmax(185px, 1fr)); gap: 14px; margin-top: 20px;
    }}
    .stat-card {{ background: var(--card-bg); border: 1px solid var(--border); border-radius: 10px; padding: 16px 18px; }}
    .stat-val {{ font-size: 1.65rem; font-weight: 700; font-family: var(--font-mono); color: var(--accent); }}
    .stat-label {{ color: var(--text-muted); font-size: 0.78rem; text-transform: uppercase; letter-spacing: 0.05em; margin-top: 4px; }}
    .controls-bar {{
      display: flex; flex-wrap: wrap; gap: 14px; justify-content: space-between; align-items: center;
      margin-bottom: 24px; background: var(--card-bg); padding: 16px 22px; border-radius: 12px; border: 1px solid var(--border);
    }}
    .filter-tabs {{ display: flex; gap: 8px; flex-wrap: wrap; }}
    .tab-btn {{
      background: transparent; border: 1px solid var(--border); color: var(--text-muted);
      padding: 7px 14px; border-radius: 8px; cursor: pointer; font-size: 0.82rem; font-weight: 600; transition: all 0.2s;
    }}
    .tab-btn.active, .tab-btn:hover {{ background: var(--accent); color: #0b0f19; border-color: var(--accent); }}
    .search-input {{
      background: #0b0f19; border: 1px solid var(--border); color: var(--text);
      padding: 9px 16px; border-radius: 8px; font-size: 0.88rem; min-width: 300px; outline: none;
    }}
    .search-input:focus {{ border-color: var(--accent); box-shadow: 0 0 0 2px var(--accent-glow); }}
    .paradox-grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(410px, 1fr)); gap: 20px; }}
    .card {{
      background: var(--card-bg); border: 1px solid var(--border); border-radius: 12px; padding: 22px;
      display: flex; flex-direction: column; transition: transform 0.15s, border-color 0.15s;
    }}
    .card:hover {{ border-color: var(--accent); transform: translateY(-2px); }}
    .card-header {{ display: flex; justify-content: space-between; align-items: flex-start; gap: 10px; margin-bottom: 10px; }}
    .card-id {{ font-family: var(--font-mono); font-size: 0.78rem; color: var(--accent); font-weight: 700; }}
    .card-title {{ font-size: 1.18rem; font-weight: 700; color: #ffffff; margin-bottom: 4px; }}
    .card-meta {{ font-size: 0.8rem; color: var(--text-muted); margin-bottom: 12px; }}
    .formulation-box {{
      background: #080c14; border-left: 3px solid var(--accent); padding: 10px 13px;
      border-radius: 0 8px 8px 0; font-style: italic; font-size: 0.85rem; color: #cbd5e1; margin-bottom: 12px;
    }}
    .formal-code {{
      background: #080c14; border: 1px solid #1a2336; border-radius: 8px; padding: 9px 12px;
      font-family: var(--font-mono); font-size: 0.78rem; color: var(--green); overflow-x: auto; margin-bottom: 12px;
    }}
    .tag-container {{
      display: flex; gap: 6px; flex-wrap: wrap; margin-top: auto; padding-top: 12px; border-top: 1px solid #1a2336;
    }}
    .tag {{ background: #1e293b; color: #cbd5e1; padding: 3px 8px; border-radius: 4px; font-size: 0.72rem; font-family: var(--font-mono); }}
    .section-title {{
      font-size: 1.4rem; font-weight: 700; color: #ffffff; margin: 48px 0 18px; display: flex; align-items: center; gap: 12px;
    }}
    .section-title::after {{ content: ""; flex: 1; height: 1px; background: var(--border); }}
    .table-container {{ background: var(--card-bg); border: 1px solid var(--border); border-radius: 12px; overflow-x: auto; margin-bottom: 28px; }}
    table {{ width: 100%; border-collapse: collapse; font-size: 0.85rem; }}
    th {{
      background: #162035; text-align: left; padding: 12px 16px; color: var(--text-muted);
      font-family: var(--font-mono); font-size: 0.75rem; text-transform: uppercase; border-bottom: 1px solid var(--border);
    }}
    td {{ padding: 12px 16px; border-bottom: 1px solid var(--border); color: #cbd5e1; vertical-align: top; }}
    tr:last-child td {{ border-bottom: none; }}
    .interactive-network-container {{
      background: var(--card-bg); border: 1px solid var(--border); border-radius: 12px; padding: 24px; margin-bottom: 32px; text-align: center;
    }}
    canvas {{ width: 100%; max-width: 1120px; height: 460px; background: #080c14; border-radius: 8px; margin: 14px 0; }}
  </style>
</head>
<body>
  <header>
    <div class="header-content">
      <div class="badge-bar">
        <span class="badge badge-primary">Project ID: DPA-001</span>
        <span class="badge badge-gold">Research Owner: Nicole Bess</span>
        <span class="badge badge-green">Sprint 2 Gate Validated (65 Verified)</span>
        <span class="badge badge-purple">Taxonomy v0.2 (Anti-Force-Fit Active)</span>
      </div>
      <h1>DAXDA Paradox Atlas</h1>
      <p class="subtitle">Evidence-First Research Corpus, Independent Validation Gate & Ground-Truth Structural Equivalence Engine</p>

      <div class="stats-grid">
        <div class="stat-card">
          <div class="stat-val" id="stat-benchmarks">{len(paradoxes)}</div>
          <div class="stat-label">Verified Corpus Records</div>
        </div>
        <div class="stat-card">
          <div class="stat-val" id="stat-sources">{len(sources)}</div>
          <div class="stat-label">Primary Historical Sources</div>
        </div>
        <div class="stat-card">
          <div class="stat-val">20 + 1</div>
          <div class="stat-label">Archetypes + Held Unclassified</div>
        </div>
        <div class="stat-card">
          <div class="stat-val" style="color: var(--gold);">{len(disputed)} / {len(rejected)}</div>
          <div class="stat-label">Disputed / Rejected Controls</div>
        </div>
        <div class="stat-card">
          <div class="stat-val" style="color: var(--green);">{m3['metrics']['precision_pct']}</div>
          <div class="stat-label">Equivalence Precision (100-GT)</div>
        </div>
        <div class="stat-card">
          <div class="stat-val" style="color: var(--green);">{m3['metrics']['recall_pct']} (F1 {m3['metrics']['f1_score']:.3f})</div>
          <div class="stat-label">Equivalence Recall & F1</div>
        </div>
      </div>
    </div>
  </header>

  <main>
    <div class="controls-bar">
      <div class="filter-tabs" id="filter-tabs">
        <button class="tab-btn active" data-filter="ALL">All ({len(paradoxes)})</button>
        <button class="tab-btn" data-filter="LOG">Logic (LOG)</button>
        <button class="tab-btn" data-filter="CMP">Computation (CMP)</button>
        <button class="tab-btn" data-filter="MAT">Math / Set (MAT)</button>
        <button class="tab-btn" data-filter="PHY">Physics (PHY)</button>
        <button class="tab-btn" data-filter="PHI">Metaphysics / Epist. (PHI)</button>
        <button class="tab-btn" data-filter="PRB">Probability (PRB)</button>
        <button class="tab-btn" data-filter="DEC">Decision / Game (DEC)</button>
        <button class="tab-btn" data-filter="UNCLASSIFIED">Held Unclassified</button>
      </div>
      <input type="text" id="search-input" class="search-input" placeholder="Search 65 verified records by name, originator, topology, archetype...">
    </div>

    <div id="result-count" style="color: var(--text-muted); font-size: 0.85rem; margin-bottom: 14px; font-family: var(--font-mono);"></div>
    <div class="paradox-grid" id="paradox-grid"></div>

    <h2 class="section-title">Structural Equivalence Validation (100-Pair Ground-Truth Benchmark)</h2>
    <div class="table-container">
      <table>
        <thead>
          <tr>
            <th>Equivalence Comparator</th>
            <th>Equiv Pairs (of 2,080)</th>
            <th>TP</th>
            <th>FP</th>
            <th>TN</th>
            <th>FN</th>
            <th>Precision</th>
            <th>Recall</th>
            <th>F1 Score</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>Model 1: v0.1 Exact Fingerprint Hash (Sprint 1 Audit)</strong></td>
            <td>0</td>
            <td>{m1['confusion_matrix']['true_positives']}</td>
            <td>{m1['confusion_matrix']['false_positives']}</td>
            <td>{m1['confusion_matrix']['true_negatives']}</td>
            <td>{m1['confusion_matrix']['false_negatives']}</td>
            <td>{m1['metrics']['precision_pct']}</td>
            <td>{m1['metrics']['recall_pct']}</td>
            <td><code>{m1['metrics']['f1_score']:.4f}</code></td>
          </tr>
          <tr>
            <td><strong>Model 2: Coarse Primary-Archetype Grouping</strong></td>
            <td>100</td>
            <td>{m2['confusion_matrix']['true_positives']}</td>
            <td>{m2['confusion_matrix']['false_positives']}</td>
            <td>{m2['confusion_matrix']['true_negatives']}</td>
            <td>{m2['confusion_matrix']['false_negatives']}</td>
            <td>{m2['metrics']['precision_pct']}</td>
            <td>{m2['metrics']['recall_pct']}</td>
            <td><code>{m2['metrics']['f1_score']:.4f}</code></td>
          </tr>
          <tr style="background: rgba(52, 211, 153, 0.06);">
            <td><strong style="color: var(--green);">Model 3: v0.2 Structural Mechanism & Topology Classifier</strong></td>
            <td><strong>17</strong></td>
            <td><strong>{m3['confusion_matrix']['true_positives']}</strong></td>
            <td><strong>{m3['confusion_matrix']['false_positives']}</strong></td>
            <td><strong>{m3['confusion_matrix']['true_negatives']}</strong></td>
            <td><strong>{m3['confusion_matrix']['false_negatives']}</strong></td>
            <td><strong style="color: var(--green);">{m3['metrics']['precision_pct']}</strong></td>
            <td><strong style="color: var(--green);">{m3['metrics']['recall_pct']}</strong></td>
            <td><code style="color: var(--green); font-weight: 700;">{m3['metrics']['f1_score']:.4f}</code></td>
          </tr>
        </tbody>
      </table>
    </div>

    <h2 class="section-title">Structural Network & Equivalence Links (65 Corpus Records)</h2>
    <div class="interactive-network-container">
      <p style="color: var(--text-muted); font-size: 0.88rem;">
        Radial domain projection of all 65 verified records; green arcs link the 17 structurally equivalent mechanism pairs detected by <code>v0.2</code>; purple nodes denote held <code>ARCH-UNCLASSIFIED</code> singletons.
      </p>
      <canvas id="network-canvas" width="1120" height="460"></canvas>
    </div>

    <h2 class="section-title">Quarantined Disputed Candidates (Independent Gate 2 & 3)</h2>
    <div class="table-container">
      <table>
        <thead>
          <tr>
            <th>Gate / Record ID</th>
            <th>Canonical Title</th>
            <th>Dispute Category</th>
            <th>Attributed Originators & Sources</th>
            <th>Formal Gate Assessment</th>
          </tr>
        </thead>
        <tbody id="disputed-tbody"></tbody>
      </table>
    </div>

    <h2 class="section-title">Negative Controls: Rejected Pseudo-Paradoxes & Fallacies</h2>
    <div class="table-container">
      <table>
        <thead>
          <tr>
            <th>Control ID</th>
            <th>Proposed Title</th>
            <th>Rejection Category</th>
            <th>Falsification Receipt</th>
            <th>Formal Refutation</th>
          </tr>
        </thead>
        <tbody id="rejected-tbody"></tbody>
      </table>
    </div>

    <h2 class="section-title">Remaining Sprint 3 Queue (Candidates Toward 100-Entry Milestone)</h2>
    <div class="table-container">
      <table>
        <thead>
          <tr>
            <th>ID</th>
            <th>Candidate Name</th>
            <th>Domain</th>
            <th>Tentative Archetype (Subject to Gate 5 Review)</th>
            <th>Status</th>
          </tr>
        </thead>
        <tbody id="catalog-tbody"></tbody>
      </table>
    </div>
  </main>

  <script>
    const RECORDS = {json.dumps(frontend_records, ensure_ascii=False)};
    const DISPUTED = {json.dumps(disputed_records, ensure_ascii=False)};
    const REJECTED = {json.dumps(rejected_records, ensure_ascii=False)};
    const QUEUED = {json.dumps(queued_candidates, ensure_ascii=False)};
    const EQUIV_PAIRS = {json.dumps(equiv_pairs, ensure_ascii=False)};

    function regimeBadgeClass(reg) {{
      if (reg === "ANTINOMY_INCONSISTENT") return "badge-red";
      if (reg === "LIMITATIVE_THEOREM_CONSISTENT") return "badge-primary";
      return "badge-purple";
    }}

    function renderGrid(filter = "ALL", search = "") {{
      const grid = document.getElementById("paradox-grid");
      grid.innerHTML = "";
      const q = search.toLowerCase().trim();

      const filtered = RECORDS.filter(b => {{
        const matchesDisc = filter === "ALL"
          ? true
          : (filter === "UNCLASSIFIED" ? b.archetype === "ARCH-UNCLASSIFIED" : b.disc === filter);
        const matchesSearch = !q || (
          b.name.toLowerCase().includes(q) ||
          b.originator.toLowerCase().includes(q) ||
          b.formulation.toLowerCase().includes(q) ||
          b.conflict.toLowerCase().includes(q) ||
          b.archetype.toLowerCase().includes(q) ||
          b.topology.toLowerCase().includes(q) ||
          b.id.toLowerCase().includes(q)
        );
        return matchesDisc && matchesSearch;
      }});

      document.getElementById("result-count").textContent = `Showing ${{filtered.length}} of ${{RECORDS.length}} verified corpus records`;

      filtered.forEach(b => {{
        const card = document.createElement("div");
        card.className = "card";
        card.innerHTML = `
          <div class="card-header">
            <div>
              <div class="card-id">${{b.id}} • ${{b.objectType}}</div>
              <div class="card-title">${{b.name}}</div>
            </div>
            <span class="badge ${{regimeBadgeClass(b.regime)}}">${{b.regime.replace(/_/g, " ")}}</span>
          </div>
          <div class="card-meta">${{b.discName}} • ${{b.originator}}</div>
          <div class="formulation-box">"${{b.formulation}}"</div>
          <div class="formal-code">${{b.formal}}</div>
          <div style="font-size: 0.81rem; color: #94a3b8; margin-bottom: 6px;">
            <strong style="color: #cbd5e1;">Conflict Signature:</strong> ${{b.conflict}}
          </div>
          <div style="font-size: 0.78rem; color: #64748b; margin-bottom: 12px;">
            <strong style="color: #94a3b8;">Primary Source:</strong> ${{b.source}}
          </div>
          <div class="tag-container">
            <span class="tag" style="color: var(--gold); border: 1px solid rgba(251,191,36,0.3);">${{b.archetype}}</span>
            <span class="tag">${{b.topology}}</span>
            <span class="tag">${{b.disc}}</span>
          </div>
        `;
        grid.appendChild(card);
      }});
    }}

    document.querySelectorAll(".tab-btn").forEach(btn => {{
      btn.addEventListener("click", () => {{
        document.querySelectorAll(".tab-btn").forEach(b => b.classList.remove("active"));
        btn.classList.add("active");
        renderGrid(btn.getAttribute("data-filter"), document.getElementById("search-input").value);
      }});
    }});

    document.getElementById("search-input").addEventListener("input", e => {{
      const active = document.querySelector(".tab-btn.active")?.getAttribute("data-filter") || "ALL";
      renderGrid(active, e.target.value);
    }});

    const dispBody = document.getElementById("disputed-tbody");
    DISPUTED.forEach(d => {{
      const tr = document.createElement("tr");
      tr.innerHTML = `
        <td style="font-family: var(--font-mono); color: var(--gold);">${{d.candidate_id}}<br>${{d.paradox_id}}</td>
        <td><strong>${{d.canonical_name}}</strong></td>
        <td>${{d.dispute_category}}</td>
        <td style="font-size: 0.8rem;">${{d.attributed_originators}}<br><em>${{d.primary_sources_cited.join("; ")}}</em></td>
        <td style="font-size: 0.82rem;">${{d.formal_assessment}}</td>
      `;
      dispBody.appendChild(tr);
    }});

    const rejBody = document.getElementById("rejected-tbody");
    REJECTED.forEach(r => {{
      const tr = document.createElement("tr");
      tr.innerHTML = `
        <td style="font-family: var(--font-mono); color: var(--red);">${{r.candidate_id}}</td>
        <td><strong>${{r.proposed_name}}</strong></td>
        <td>${{r.rejection_category}}</td>
        <td><code style="color: var(--gold);">${{r.falsification_receipt}}</code></td>
        <td style="font-size: 0.82rem;">${{r.formal_refutation}}</td>
      `;
      rejBody.appendChild(tr);
    }});

    const catBody = document.getElementById("catalog-tbody");
    QUEUED.forEach(c => {{
      const disc = c.id.split("-")[1];
      const tr = document.createElement("tr");
      tr.innerHTML = `
        <td style="font-family: var(--font-mono); color: var(--accent);">${{c.id}}</td>
        <td><strong>${{c.name}}</strong></td>
        <td><span class="badge badge-primary">${{disc}}</span></td>
        <td><code style="color: var(--gold);">${{c.archetype}}</code></td>
        <td><span class="badge badge-gold">${{c.status}}</span></td>
      `;
      catBody.appendChild(tr);
    }});

    // Render 65-node Radial Network with v0.2 Structural Equivalence Arcs
    const canvas = document.getElementById("network-canvas");
    const ctx = canvas.getContext("2d");
    const cx = canvas.width / 2;
    const cy = canvas.height / 2;
    const rx = 460;
    const ry = 185;

    const posMap = {{}};
    RECORDS.forEach((rec, idx) => {{
      const angle = (2 * Math.PI * idx) / RECORDS.length - Math.PI / 2;
      posMap[rec.id] = {{
        x: cx + rx * Math.cos(angle),
        y: cy + ry * Math.sin(angle),
        rec
      }};
    }});

    function drawNetwork() {{
      ctx.clearRect(0, 0, canvas.width, canvas.height);

      // Draw structural equivalence chords
      EQUIV_PAIRS.forEach(ep => {{
        const parts = ep.pair.split(" <-> ");
        const p1 = posMap[parts[0]];
        const p2 = posMap[parts[1]];
        if (!p1 || !p2) return;
        ctx.strokeStyle = "rgba(52, 211, 153, 0.55)";
        ctx.lineWidth = 1.6;
        ctx.beginPath();
        ctx.moveTo(p1.x, p1.y);
        ctx.quadraticCurveTo(cx, cy, p2.x, p2.y);
        ctx.stroke();
      }});

      Object.values(posMap).forEach(node => {{
        const isUnclass = node.rec.archetype === "ARCH-UNCLASSIFIED";
        const isTheorem = node.rec.regime === "LIMITATIVE_THEOREM_CONSISTENT";
        ctx.fillStyle = isUnclass ? "#c084fc" : (isTheorem ? "#fbbf24" : "#38bdf8");
        ctx.beginPath();
        ctx.arc(node.x, node.y, isUnclass ? 6.5 : 4.8, 0, Math.PI * 2);
        ctx.fill();

        ctx.fillStyle = "#94a3b8";
        ctx.font = "9px ui-monospace, monospace";
        const shortId = node.rec.id.replace("DPA-", "");
        ctx.fillText(shortId, node.x - 18, node.y - 8);
      }});
    }}

    drawNetwork();
    renderGrid();
  </script>
</body>
</html>
"""

    html_file = base_dir / "07_VISUALIZATION" / "paradox_mapper" / "index.html"
    html_file.write_text(html_content, encoding="utf-8")
    print(f"Synchronized {html_file} with {len(paradoxes)} verified records, {len(disputed)} disputed, {len(rejected)} rejected, and 17 v0.2 equivalence links!")


if __name__ == "__main__":
    update_visualization_html(BASE_DIR)
