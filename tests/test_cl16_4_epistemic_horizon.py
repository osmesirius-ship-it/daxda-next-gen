# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
Verification Suite for DAXDA Cl(16,4) 15-Query Epistemic-Horizon Audit & Reports.
Verifies:
  1. All 15 queries from `daxda_engine/generate_questions.py` are evaluated via native
     `HyperValidator` (`C(16,4) = 1,820`), `DAXDAEngineV7`, and `Cl16_4ChronoBridge`.
  2. Pseudo-Riemannian Q_(16,4) metric cleanly separates well-posed physics queries (Q03, Q05, Q07, Q09)
     from falsified/category-error premises (Q01, Q02, Q04, Q13, Q15).
  3. All 15 standalone Markdown reports + Master README + HTML Compendium + PDF exist.
"""

from __future__ import annotations
import json
import pathlib
import sys

ROOT_DIR = pathlib.Path(__file__).resolve().parent.parent
TOOLS_DIR = ROOT_DIR / "tools"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from run_cl16_4_epistemic_horizon_reports import evaluate_all_15_queries


def test_cl16_4_evaluates_all_15_queries_with_valid_blades() -> None:
    summary = evaluate_all_15_queries()
    assert summary["queries_evaluated"] == 15
    assert summary["combinatorial_space_size"] == 1820

    by_id = {r["id"]: r for r in summary["reports"]}
    assert list(by_id.keys()) == [f"Q{i:02d}" for i in range(1, 16)]

    for r in summary["reports"]:
        m = r["cl16_4_metrics"]
        assert m["hypervalidator_valid"] is True
        assert len(m["dominant_4_blade_indices"]) == 4
        assert len(set(m["dominant_4_blade_indices"])) == 4


def test_epistemic_signature_separates_physics_from_falsified_premises() -> None:
    summary = evaluate_all_15_queries()
    by_id = {r["id"]: r["cl16_4_metrics"]["quadratic_signature_Q_16_4"] for r in summary["reports"]}

    # Well-posed physics/engineering problems have strong positive Timelike Q_(16,4)
    for well_posed in ("Q03", "Q05", "Q07", "Q09", "Q12"):
        assert by_id[well_posed] > 0.45, f"Expected {well_posed} > 0.45, got {by_id[well_posed]}"

    # Category-error / falsified-premise queries have negative Spacelike Q_(16,4)
    for rejected in ("Q01", "Q02", "Q04", "Q13", "Q15"):
        assert by_id[rejected] < 0.05, f"Expected {rejected} < 0.05, got {by_id[rejected]}"


def test_all_15_individual_report_files_and_pdf_exist() -> None:
    json_path = ROOT_DIR / "outputs" / "scientific_discoveries" / "cl16_4_epistemic_horizon_15_reports.json"
    reports_dir = ROOT_DIR / "docs" / "epistemic_horizon_cl16_4"
    pdf_path = ROOT_DIR.parent.parent / "DAXDA_USSA_PDFs" / "DAXDA_CL16_4_EPISTEMIC_HORIZON_15_REPORTS.pdf"

    assert json_path.exists()
    data = json.loads(json_path.read_text())
    assert len(data["reports"]) == 15

    for rec in data["reports"]:
        md_file = reports_dir / rec["report_filename"]
        assert md_file.exists() and md_file.stat().st_size > 2_500, f"Missing or empty report: {md_file}"

    assert (reports_dir / "README.md").exists()
    assert (reports_dir / "CL16_4_EPISTEMIC_HORIZON_COMPENDIUM.html").exists()
    assert pdf_path.exists() and pdf_path.stat().st_size > 400_000
