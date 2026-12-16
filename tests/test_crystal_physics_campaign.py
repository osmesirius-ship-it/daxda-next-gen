# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
Verification Suite for the DAXDA Weekend 32-Crystal Solid-State Physics Campaign & Compendium.
Checks:
  1. 32 distinct functional crystals (`CRYS-01` .. `CRYS-32`) and 160 parametric operating states.
  2. Complete representation across all 7 Bravais crystal systems.
  3. Physical & thermodynamic bounds (no over-unity free-energy efficiencies; exact equations).
  4. Complete 3-part narrative explanations ("what_it_is", "how_it_conducts", "energy_and_light") for every crystal.
  5. Generated Markdown, HTML, and multi-page PDF compendium existence.
"""

from __future__ import annotations
import json
import pathlib
import sys

ROOT_DIR = pathlib.Path(__file__).resolve().parent.parent
TOOLS_DIR = ROOT_DIR / "tools"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from daxda_crystal_physics_campaign import ALL_SEVEN_SYSTEMS, run_crystal_campaign


def test_thirty_two_crystals_and_all_seven_systems() -> None:
    res = run_crystal_campaign()
    assert res["crystals_evaluated"] == 32
    assert res["parametric_states_evaluated"] == 160
    assert res["crystal_systems_covered"] == 7

    for sys_name in ALL_SEVEN_SYSTEMS:
        assert len(res["seven_crystal_system_index"][sys_name]) >= 1, f"Missing crystal system: {sys_name}"

    ids = [c["id"] for c in res["catalog"]]
    assert ids == [f"CRYS-{i:02d}" for i in range(1, 33)]


def test_physical_equations_and_thermodynamic_bounds() -> None:
    res = run_crystal_campaign()
    by_id = {c["id"]: c for c in res["catalog"]}

    # Quartz high-voltage piezoelectric check
    quartz = by_id["CRYS-01"]
    assert quartz["computed_metrics"]["open_circuit_voltage_V_at_10MPa_2mm"] > 1000.0
    assert quartz["absorption_edge_nm"] < 145.0

    # PMN-PT giant piezoelectric energy density > PZT > Quartz
    pmn = by_id["CRYS-07"]["computed_metrics"]["energy_density_mJ_per_cm3_at_10MPa"]
    pzt = by_id["CRYS-06"]["computed_metrics"]["energy_density_mJ_per_cm3_at_10MPa"]
    qtz = quartz["computed_metrics"]["energy_density_mJ_per_cm3_at_10MPa"]
    assert pmn > pzt > qtz > 0.0

    # Laser quantum-defect efficiency strictly < 100% (1st Law conservation)
    for cid in ("CRYS-16", "CRYS-17", "CRYS-18", "CRYS-19"):
        qd = by_id[cid]["computed_metrics"]["quantum_defect_limit_pct"]
        assert 50.0 < qd < 100.0

    # Thermoelectric Carnot bound check (eta_TE < eta_Carnot < 100%)
    te = by_id["CRYS-22"]["computed_metrics"]
    assert 0.0 < te["max_thermoelectric_conversion_pct"] < te["carnot_limit_pct"] < 100.0

    # YBCO zero DC resistance below Tc = 93 K
    ybco = by_id["CRYS-26"]["computed_metrics"]
    assert ybco["critical_temperature_Tc_K"] == 93.0
    assert ybco["dc_resistance_below_Tc_ohm"] == 0.0


def test_every_crystal_has_full_three_section_explanation_and_outputs() -> None:
    state_path = ROOT_DIR / "outputs" / "scientific_discoveries" / "campaign_weekend_crystal_physics_state.json"
    assert state_path.exists()
    data = json.loads(state_path.read_text())

    for item in data["catalog"]:
        for key in ("what_it_is", "how_it_conducts", "energy_and_light"):
            paras = item[key]
            assert isinstance(paras, list) and len(paras) >= 3, f"{item['id']} missing 3 paragraphs in {key}"
            assert sum(len(p) for p in paras) >= 450, f"{item['id']} {key} prose too short"

    md_path = ROOT_DIR / "docs" / "crystals" / "CRYSTAL_ENERGY_AND_LIGHT_COMPENDIUM.md"
    html_path = ROOT_DIR / "docs" / "crystals" / "CRYSTAL_ENERGY_AND_LIGHT_COMPENDIUM.html"
    pdf_path = ROOT_DIR.parent.parent / "DAXDA_USSA_PDFs" / "DAXDA_WEEKEND_CRYSTAL_PHYSICS_COMPENDIUM.pdf"

    assert md_path.exists() and md_path.stat().st_size > 80_000
    assert html_path.exists() and html_path.stat().st_size > 120_000
    assert pdf_path.exists() and pdf_path.stat().st_size > 500_000
