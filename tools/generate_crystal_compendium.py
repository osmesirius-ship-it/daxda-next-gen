#!/usr/bin/env python3
# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA Weekend 32-Crystal Encyclopedia Generator (2–3 Pages Per Crystal Edition)
===============================================================================
Generates a comprehensive, richly illustrated solid-state physics & mineralogy
encyclopedia covering ALL 7 Bravais crystal systems, 32 crystallographic point
groups, and 32 natural & synthetic functional crystals (~75–90 PDF pages total,
2–3 dedicated pages per crystal):
  - Markdown Master Encyclopedia (`docs/crystals/CRYSTAL_ENERGY_AND_LIGHT_COMPENDIUM.md`)
  - Interactive & Print-Paginated HTML Edition (`docs/crystals/CRYSTAL_ENERGY_AND_LIGHT_COMPENDIUM.html`)
  - Compiled via Headless Chrome to `DAXDA_USSA_PDFs/DAXDA_WEEKEND_CRYSTAL_PHYSICS_COMPENDIUM.pdf`
"""

from __future__ import annotations
import html
import json
import pathlib
from typing import Any, Dict, List, Tuple

BASE_DIR = pathlib.Path(__file__).resolve().parent.parent
CAMPAIGN_JSON = BASE_DIR / "outputs" / "scientific_discoveries" / "campaign_weekend_crystal_physics_state.json"
DOCS_CRYSTALS_DIR = BASE_DIR / "docs" / "crystals"
PDF_OUT_DIR = BASE_DIR.parent.parent / "DAXDA_USSA_PDFs"
COVER_IMAGE_PATH = BASE_DIR / "assets" / "generated_art" / "crystal_compendium_cover.webp"

SEVEN_SYSTEMS_TAXONOMY: List[Tuple[str, str, str, str, str]] = [
    (
        "1. Triclinic",
        "a ≠ b ≠ c  |  α ≠ β ≠ γ ≠ 90°",
        "1 Bravais Lattice (P) · Point Groups: 1, -1",
        "Lowest symmetry; extreme directional mechanical & excitonic anisotropy",
        "Kyanite (Al2SiO5), Triclinic Single-Crystal Rubrene (CRYS-31)",
    ),
    (
        "2. Monoclinic",
        "a ≠ b ≠ c  |  α = γ = 90° ≠ β",
        "2 Bravais Lattices (P, C) · Point Groups: 2, m, 2/m",
        "Polar unique b-axis in 2/m-broken phases; ferroelectrics & persistent traps",
        "Rochelle Salt (CRYS-03), LSO:Ce (CRYS-27), SrAl2O4:Eu,Dy (CRYS-28)",
    ),
    (
        "3. Orthorhombic",
        "a ≠ b ≠ c  |  α = β = γ = 90°",
        "4 Lattices (P, C, I, F) · Groups: 222, mm2, mmm",
        "Three perpendicular unequal axes; 1D battery channels, SHG & CuO2 planes",
        "Topaz (CRYS-04), Alexandrite (CRYS-17), KTP (CRYS-21), LiFePO4 (CRYS-25), YBCO (CRYS-26)",
    ),
    (
        "4. Tetragonal",
        "a = b ≠ c  |  α = β = γ = 90°",
        "2 Lattices (P, I) · Groups: 4, -4, 4/m, 422, 4mm, -42m, 4/mmm",
        "Elongated c-axis prism; giant perovskite dipoles & water-splitting photoanodes",
        "PZT & BaTiO3 (CRYS-06), FAPbI3 (CRYS-14), Rutile TiO2 & CIGS (CRYS-30)",
    ),
    (
        "5. Trigonal (Rhombohedral)",
        "a = b = c (α=β=γ≠90°) or Hexagonal axes",
        "1 R / P Lattice · Groups: 3, -3, 32, 3m, -3m",
        "3-fold screw/polar axes; master piezoelectrics, Pockels modulators & lasers",
        "Quartz (CRYS-01), Tourmaline (CRYS-02), Calcite (CRYS-05), Ruby/Ti:Al2O3 (CRYS-16), LiNbO3 (CRYS-20), BBO (CRYS-21), Bi2Te3 (CRYS-22)",
    ),
    (
        "6. Hexagonal",
        "a = b ≠ c  |  α = β = 90°, γ = 120°",
        "1 Lattice (P) · Groups: 6, -6, 6/m, 622, 6mm, -6m2, 6/mmm",
        "Polar wurtzite c-axis creating 2D electron gases (2DEG) & blue/UV LEDs",
        "Wurtzite ZnS (CRYS-08), GaN / InGaN (CRYS-11), 4H-SiC (CRYS-12), Emerald (CRYS-17)",
    ),
    (
        "7. Cubic (Isometric)",
        "a = b = c  |  α = β = γ = 90°",
        "3 Lattices (P, I, F) · Groups: 23, m-3, 432, -43m, m-3m",
        "Highest symmetry; isotropic laser garnets, solar wafers, superionics & diamond",
        "CaF2 (CRYS-04), Si (CRYS-09), GaAs (CRYS-10), CdTe/CZT (CRYS-13), InP (CRYS-15), Nd/Yb:YAG (CRYS-18/19), FeS2/PbS (CRYS-23), LLZO (CRYS-24), YIG (CRYS-29), Diamond (CRYS-32)",
    ),
]


MODE_TRANSDUCTION_LABELS: Dict[str, Tuple[str, str, str, str]] = {
    "piezoelectric": (
        "Mechanical Stress σ (MPa)",
        "Non-Centrosymmetric Dipole Shift ΔP",
        "High-V Impulse / AC Harvest",
        "Non-centrosymmetric (20/32 point groups); zero free-carrier shorting",
    ),
    "pyroelectric_nonlinear_optic": (
        "Thermal Ramp dT/dt or Laser E-Field",
        "Polar Axis ΔP_s / Nonlinear χ(2)",
        "Pyro Current / Frequency-Doubled Beam",
        "Polar crystal class (10/32 point groups) or strong birefringent Δn",
    ),
    "photovoltaic": (
        "Solar Photons (hν ≥ E_g)",
        "Built-In p-n / Heterojunction Field",
        "Continuous DC Spacecraft Power",
        "Semiconductor band transport (E_g ≈ 0.95–1.55 eV optimal AM0/AM1.5)",
    ),
    "electroluminescent_semiconductor": (
        "Low-Voltage Forward DC Current",
        "Direct-Gap Quantum-Well Recombination",
        "Coherent Laser / Narrowband LED Light",
        "Direct momentum-matched bandgap (k_e = k_h) + high radiative yield",
    ),
    "laser_gain": (
        "Optical Pump Photons (λ_pump)",
        "3d / 4f Metastable Population Inversion",
        "Phase-Locked Stimulated Laser Beam",
        "Insulating high-κ crystal host shielding sharp or vibronic ion levels",
    ),
    "scintillator": (
        "Ionizing X-Ray / Gamma / Cosmic Ray",
        "e⁻/h⁺ Track -> Activator 5d→4f",
        "Nanosecond Countable Visible Flash",
        "High-Z dense wide-gap lattice transparent to Stokes-shifted emission",
    ),
    "betavoltaic_quantum_emitter": (
        "β⁻ Radioisotope or 532 nm Pump",
        "Ultra-Wide-Gap sp³ Diode / Spin Defect",
        "50-Yr μW Power / Room-Temp Single Photon",
        "Stiff covalent sp³ lattice with extreme radiation threshold & Debye T",
    ),
    "thermoelectric": (
        "Heat Flux Across ΔT = T_hot - T_cold",
        "Seebeck Carrier Diffusion (Phonon-Glass)",
        "Solid-State RTG Spacecraft Electricity",
        "Degenerate narrow-gap bands (high S²σ) + anharmonic low κ phonon scattering",
    ),
    "superionic_battery": (
        "Electrochemical Potential μ_Li",
        "Sublattice Li⁺ Vacancy/Tunnel Hopping",
        "High-Density Fire-Safe Energy Storage",
        "11-order gap: liquid-like σ_ion (~1 mS/cm) vs. strict σ_elec ~ 10⁻¹⁴ S/cm",
    ),
    "superconductor": (
        "Cryogenic Cooling Below T_c = 93 K",
        "2D CuO₂ d-Wave Cooper-Pair Condensate",
        "R = 0.0 Ω Supercurrent & >20 T Magnet",
        "Macroscopic phase coherence + quantized vortex flux pinning on nanoprecipitates",
    ),
    "persistent_luminescence": (
        "Minutes of Ambient UV / Blue Light",
        "0.65 eV Dy³⁺ Electron-Trap Reservoir",
        "12-Hour Zero-Watt 520 nm Night Glow",
        "Room-temp k_B T (~0.026 eV) thermally trickles trapped e⁻ back to Eu²⁺",
    ),
    "magnonic_faraday": (
        "Microwave Spin Wave or Laser Beam",
        "Precessing Fe³⁺ Sublattice / Faraday θ_F",
        "Zero-Joule Magnon / One-Way Optical Diode",
        "Ferrimagnetic insulator (α ~ 3×10⁻⁵) breaking optical time-reversal symmetry",
    ),
    "triplet_fission_photonic": (
        "1 High-Energy Blue Photon (hν ≥ 2 E_T1)",
        "π-Stacked Singlet → 2 Triplet Fission",
        "~195% Exciton Yield (~44.5% Si Tandem)",
        "Low-symmetry triclinic/orthorhombic molecular crystal orbital coupling",
    ),
}


def render_taxonomy_svg() -> str:
    """Renders the nested crystallographic symmetry hierarchy (32 Point Groups -> 20 Piezo -> 10 Pyro -> Ferroelectric)."""
    return """<svg viewBox="0 0 960 225" role="img" aria-label="Hierarchy of the 32 crystallographic point groups" style="width:100%;height:auto;display:block;border-radius:14px;background:#070d19;margin:14px 0 18px;">
  <g font-family="system-ui, -apple-system, sans-serif">
    <rect x="14" y="14" width="932" height="197" rx="12" fill="#0d1629" stroke="#334155" stroke-width="1.5"/>
    <text x="480" y="38" fill="#38bdf8" font-size="13" font-weight="800" text-anchor="middle">SYMMETRY DICTATES FUNCTION — HOW THE 32 CRYSTALLOGRAPHIC POINT GROUPS UNLOCK ENERGY &amp; LIGHT</text>

    <!-- Centrosymmetric 11 -->
    <rect x="32" y="54" width="255" height="140" rx="10" fill="#111c33" stroke="#64748b" stroke-width="1.5"/>
    <text x="159" y="78" fill="#e2e8f0" font-size="12" font-weight="800" text-anchor="middle">11 CENTROSYMMETRIC CLASSES</text>
    <text x="159" y="96" fill="#94a3b8" font-size="10.5" text-anchor="middle">Possess Inversion Center (-1)</text>
    <text x="159" y="116" fill="#cbd5e1" font-size="10.5" text-anchor="middle">Zero Bulk Piezoelectricity / χ(2)</text>
    <text x="159" y="138" fill="#38bdf8" font-size="10.5" font-weight="700" text-anchor="middle">Champions of Solar, Lasers, Batteries,</text>
    <text x="159" y="154" fill="#38bdf8" font-size="10.5" font-weight="700" text-anchor="middle">Superconductors &amp; Phonon Transport:</text>
    <text x="159" y="174" fill="#fde047" font-size="10.2" text-anchor="middle">Si · Diamond · YAG · Calcite · LLZO · YBCO</text>

    <!-- Non-centrosymmetric 21 -> 20 Piezo -> 10 Pyro -> Ferro -->
    <rect x="306" y="54" width="622" height="140" rx="10" fill="#10203b" stroke="#38bdf8" stroke-width="1.8"/>
    <text x="617" y="75" fill="#7dd3fc" font-size="12" font-weight="800" text-anchor="middle">21 NON-CENTROSYMMETRIC → 20 PIEZOELECTRIC CLASSES (Stress ↔ Voltage &amp; χ(2) SHG)</text>
    <text x="415" y="102" fill="#cbd5e1" font-size="10.5" text-anchor="middle">Non-Polar Piezo + Nonlinear:</text>
    <text x="415" y="120" fill="#fde047" font-size="10.5" font-weight="700" text-anchor="middle">Quartz (32) · GaAs (-43m)</text>
    <text x="415" y="138" fill="#fde047" font-size="10.5" font-weight="700" text-anchor="middle">InP · CdTe · Sphalerite ZnS</text>
    <text x="415" y="160" fill="#94a3b8" font-size="9.8" text-anchor="middle">(Group 432 is the sole non-piezo exception)</text>

    <rect x="530" y="86" width="382" height="96" rx="9" fill="#172554" stroke="#a78bfa" stroke-width="1.6"/>
    <text x="721" y="106" fill="#ddd6fe" font-size="11.2" font-weight="800" text-anchor="middle">10 POLAR / PYROELECTRIC CLASSES (dT/dt → Current)</text>
    <text x="615" y="132" fill="#e2e8f0" font-size="10.2" text-anchor="middle">Fixed Polar Axis:</text>
    <text x="615" y="149" fill="#5eead4" font-size="10.3" font-weight="700" text-anchor="middle">Tourmaline · GaN · 4H-SiC</text>
    <text x="615" y="166" fill="#5eead4" font-size="10.3" font-weight="700" text-anchor="middle">Wurtzite ZnS · KTP · BBO</text>

    <rect x="706" y="116" width="194" height="56" rx="7" fill="#311042" stroke="#f472b6" stroke-width="1.5"/>
    <text x="803" y="135" fill="#fbcfe8" font-size="10.5" font-weight="800" text-anchor="middle">FERROELECTRIC SUBSET</text>
    <text x="803" y="151" fill="#fde047" font-size="9.8" font-weight="700" text-anchor="middle">Switchable +/- Domains:</text>
    <text x="803" y="165" fill="#fde047" font-size="9.8" text-anchor="middle">LiNbO3 · PZT · BaTiO3 · PMN-PT</text>
  </g>
</svg>"""


def render_crystal_svg(item: Dict[str, Any]) -> str:
    """Renders a 3-panel vector SVG per crystal: Unit-Cell Geometry | Bandgap Window | Transduction Pathway."""
    name = item["name"]
    formula = item["formula"]
    eg = float(item["bandgap_eV"])
    cutoff = item["absorption_edge_nm"]
    accent = item["accent"]
    mode = item["mode"]
    sys_name = item["system"]

    in_lbl, mid_lbl, out_lbl, _ = MODE_TRANSDUCTION_LABELS.get(
        mode, ("External Input", "Crystal Lattice Coupling", "Converted Output", "")
    )
    bg_bar_h = 8 if eg == 0 else min(104, max(20, int(eg * 9.2)))
    cb_y = 146 - bg_bar_h
    cutoff_txt = f"λ_edge ≈ {cutoff} nm" if cutoff is not None else "d-Wave Cooper Condensate (E_g = 0)"

    # Customize polygon silhouette slightly by crystal system
    sys_low = sys_name.lower()
    if "cubic" in sys_low:
        poly = "111,70 211,70 211,170 111,170"
    elif "hexagonal" in sys_low or "trigonal" in sys_low:
        poly = "161,56 224,88 224,152 161,184 98,152 98,88"
    elif "tetragonal" in sys_low:
        poly = "124,54 198,54 198,186 124,186"
    elif "orthorhombic" in sys_low:
        poly = "106,66 216,66 216,174 106,174"
    elif "monoclinic" in sys_low:
        poly = "122,64 222,64 200,176 100,176"
    else:  # Triclinic
        poly = "130,58 224,74 194,182 98,166"

    return f"""<svg viewBox="0 0 960 214" role="img" aria-label="{html.escape(name)} lattice and transduction diagram" style="width:100%;height:auto;display:block;border-radius:12px;background:#080e1c;margin:12px 0 14px;">
  <g font-family="system-ui, -apple-system, sans-serif">
    <!-- Left Panel: Unit Cell Geometry -->
    <rect x="14" y="14" width="292" height="186" rx="10" fill="#0e172a" stroke="{accent}" stroke-width="1.6"/>
    <text x="160" y="35" fill="{accent}" font-size="11" font-weight="800" text-anchor="middle">{html.escape(sys_name.upper()[:30])}</text>
    <polygon points="{poly}" fill="none" stroke="{accent}" stroke-width="2" opacity="0.9"/>
    <line x1="98" y1="120" x2="224" y2="120" stroke="#475569" stroke-width="1.1" stroke-dasharray="4 3"/>
    <line x1="161" y1="54" x2="161" y2="186" stroke="#475569" stroke-width="1.1" stroke-dasharray="4 3"/>
    <circle cx="161" cy="120" r="8.5" fill="#fde047"/>
    <circle cx="128" cy="88" r="5.5" fill="{accent}"/>
    <circle cx="194" cy="88" r="5.5" fill="{accent}"/>
    <circle cx="128" cy="152" r="5.5" fill="{accent}"/>
    <circle cx="194" cy="152" r="5.5" fill="{accent}"/>
    <text x="160" y="193" fill="#cbd5e1" font-size="10.2" text-anchor="middle">{html.escape(formula[:36])}</text>

    <!-- Middle Panel: Electronic Bandgap Eg -->
    <rect x="320" y="14" width="276" height="186" rx="10" fill="#0e172a" stroke="#334155" stroke-width="1.5"/>
    <text x="458" y="35" fill="#e2e8f0" font-size="11" font-weight="800" text-anchor="middle">BAND STRUCTURE · Eg = {eg} eV</text>
    <rect x="354" y="{max(44, cb_y - 24)}" width="208" height="23" rx="5" fill="#1e3a8a" stroke="#60a5fa" stroke-width="1.3"/>
    <text x="458" y="{max(59, cb_y - 9)}" fill="#bfdbfe" font-size="10.2" font-weight="700" text-anchor="middle">Conduction / Excited States</text>
    <line x1="458" y1="{max(69, cb_y + 1)}" x2="458" y2="145" stroke="{accent}" stroke-width="2" stroke-dasharray="4 3"/>
    <rect x="354" y="147" width="208" height="23" rx="5" fill="#064e3b" stroke="#34d399" stroke-width="1.3"/>
    <text x="458" y="162" fill="#a7f3d0" font-size="10.2" font-weight="700" text-anchor="middle">Valence / Ground Manifold</text>
    <text x="458" y="191" fill="#94a3b8" font-size="10.3" text-anchor="middle">{html.escape(cutoff_txt)}</text>

    <!-- Right Panel: First-Law Transduction Flow -->
    <rect x="610" y="14" width="336" height="186" rx="10" fill="#0e172a" stroke="{accent}" stroke-width="1.6"/>
    <text x="778" y="35" fill="{accent}" font-size="11" font-weight="800" text-anchor="middle">1ST-LAW TRANSDUCTION PATHWAY</text>
    <rect x="632" y="50" width="292" height="33" rx="7" fill="#172554" stroke="#3b82f6"/>
    <text x="778" y="71" fill="#dbeafe" font-size="10.8" font-weight="700" text-anchor="middle">IN: {html.escape(in_lbl)}</text>
    <text x="778" y="97" fill="#94a3b8" font-size="13" font-weight="900" text-anchor="middle">↓</text>
    <rect x="632" y="104" width="292" height="33" rx="7" fill="#1e1b4b" stroke="#a78bfa"/>
    <text x="778" y="125" fill="#ede9fe" font-size="10.8" font-weight="700" text-anchor="middle">{html.escape(mid_lbl)}</text>
    <text x="778" y="151" fill="#94a3b8" font-size="13" font-weight="900" text-anchor="middle">↓</text>
    <rect x="632" y="157" width="292" height="31" rx="7" fill="#064e3b" stroke="#34d399"/>
    <text x="778" y="177" fill="#d1fae5" font-size="10.8" font-weight="800" text-anchor="middle">OUT: {html.escape(out_lbl)}</text>
  </g>
</svg>"""


def build_compendium_markdown(campaign_data: Dict[str, Any]) -> str:
    lines = [
        "# THE DAXDA 32-CRYSTAL SOLID-STATE PHYSICS & OPTOELECTRONICS COMPENDIUM",
        "## All 7 Bravais Crystal Systems, 32 Point Groups, Charge/Ion/Phonon/Spin Conduction & Real Energy/Light Engines",
        "",
        f"**Campaign ID:** `{campaign_data['campaign_id']}` · **Crystals Evaluated:** `{campaign_data['crystals_evaluated']}` · **Parametric States:** `{campaign_data['parametric_states_evaluated']}`  ",
        f"**SHA-256 Receipt:** `{campaign_data['receipt_sha256']}`  ",
        f"**Thermodynamic Law:** {campaign_data['thermodynamic_boundary']}",
        "",
        "---",
        "",
        "## Section 0 — Complete Taxonomy of the 7 Bravais Crystal Systems",
        "",
        "| Crystal System | Unit-Cell Axial & Angular Constraints | Bravais Lattices & Point Groups | Physical Conduction/Optic Signature | Exemplar Crystals in Compendium |",
        "|---|---|---|---|---|",
    ]
    for row in SEVEN_SYSTEMS_TAXONOMY:
        lines.append(f"| **{row[0]}** | `{row[1]}` | {row[2]} | {row[3]} | {row[4]} |")
    lines.extend(["", "---", ""])

    for item in campaign_data["catalog"]:
        cid = item["id"]
        cutoff_str = f"{item['absorption_edge_nm']} nm" if item["absorption_edge_nm"] else "Superconducting Condensate"
        lines.extend([
            f"## {cid}: {item['name']} (`{item['formula']}`)",
            f"* **Role:** {item['category']}",
            f"* **Crystal System & Symmetry:** {item['system']} — `{item['space_group']}`",
            f"* **Physical Properties:** Density `{item['density']} g/cm³` · Mohs `{item['mohs']}` · Permittivity `ε_r = {item['eps_r']}`",
            f"* **Bandgap & Conduction:** `E_g = {item['bandgap_eV']} eV` (`λ_c ≈ {cutoff_str}`) · Electrical `σ = {item['sigma_S_m']} S/m` · Phonon Thermal `κ = {item['kappa_W_mK']} W/m·K`",
            f"* **Growth & Synthesis:** {item['growth']}",
            f"* **Campaign Metrics:** `{json.dumps(item['computed_metrics'])}`",
            "",
            "### Section I — What It Is (Atomic Lattice, Symmetry & Formation)",
            *(f"{p}\n" for p in item["what_it_is"]),
            "### Section II — How It Conducts (Electrons, Holes, Ions, Phonons, Spins & Photons)",
            *(f"{p}\n" for p in item["how_it_conducts"]),
            "### Section III — Overall Functions & Real Possibilities as Energy or Light Sources",
            *(f"{p}\n" for p in item["energy_and_light"]),
            "#### Parametric Operating Envelope (5-Regime Campaign Sweep)",
            *(f"- **{s['regime']}:** {s['primary_output']} ({s['secondary_output']})" for s in item["parametric_sweep"]),
            "",
            "---",
            "",
        ])
    return "\n".join(lines)


CSS_COMPENDIUM = """
:root {
  --brand-light: #0284c7;
  --brand-dark: #38bdf8;
  --accent: var(--brand-light);
  --surface: #f8fafc;
  --card: #ffffff;
  --ink: #0f172a;
  --muted: #475569;
  --border: #cbd5e1;
  --spec-bg: #f1f5f9;

  /* Fallback for browsers without light-dark() support */
  @media (prefers-color-scheme: dark) {
    --accent: var(--brand-dark);
    --surface: #090e1a;
    --card: #111827;
    --ink: #f1f5f9;
    --muted: #94a3b8;
    --border: #1e293b;
    --spec-bg: #0f172a;
  }

  @supports (color: light-dark(white, black)) {
    --accent: light-dark(var(--brand-light), var(--brand-dark));
  }

  color-scheme: light dark;
  accent-color: var(--accent);
}

* { box-sizing: border-box; }

body {
  margin: 0;
  font-family: "Inter", system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, serif;
  background: var(--surface);
  color: var(--ink);
  line-height: 1.62;
}

.wrap {
  max-width: 1060px;
  margin: 24px auto 64px;
  padding: 0 24px;
}

.hero-cover {
  color-scheme: only dark;
  background: linear-gradient(140deg, #050a14 0%, #0f172a 55%, #16223b 100%);
  color: #f8fafc;
  accent-color: var(--accent);
  border: 2px solid #334155;
  border-radius: 20px;
  padding: 34px;
  margin-bottom: 28px;
  display: grid;
  grid-template-columns: 1.38fr 0.82fr;
  gap: 26px;
  align-items: center;
}

@media (max-width: 760px) {
  .hero-cover { grid-template-columns: 1fr; }
}

.hero-cover h1 {
  margin: 10px 0 12px;
  font-size: clamp(1.8rem, 3.1vw, 2.45rem);
  line-height: 1.15;
  color: #ffffff;
}

.hero-art {
  width: 100%;
  border-radius: 14px;
  border: 1.5px solid #38bdf8;
  box-shadow: 0 12px 28px rgba(0,0,0,0.45);
}

.badge {
  display: inline-block;
  padding: 4px 11px;
  border-radius: 999px;
  font-size: 0.74rem;
  font-weight: 800;
  letter-spacing: 0.05em;
  text-transform: uppercase;
  background: #0c2b48;
  color: #7dd3fc;
  border: 1px solid #0284c7;
  margin-right: 6px;
  margin-bottom: 6px;
}

.table-wrapper {
  overflow: auto;
  max-inline-size: 100%;
  container-type: inline-size;
  border: 1px solid var(--border);
  border-radius: 14px;
  margin: 16px 0 28px;
}

table {
  width: 100%;
  border-collapse: separate;
  border-spacing: 0;
  font-size: 0.85rem;
}

thead {
  position: sticky;
  inset-block-start: 0;
  z-index: 1;
  background: var(--card);
}

th, td {
  text-align: left;
  padding: 8px 11px;
  border-bottom: 1px solid var(--border);
  vertical-align: top;
}

tbody th {
  position: sticky;
  inset-inline-start: 0;
  background: var(--card);
}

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

.crystal-chapter {
  background: var(--card);
  border: 1.5px solid var(--border);
  border-radius: 18px;
  padding: 28px 32px;
  margin-bottom: 30px;
}

.chapter-head {
  border-bottom: 2px solid var(--border);
  padding-bottom: 12px;
  margin-bottom: 14px;
}

.chapter-id {
  font-size: 0.8rem;
  font-weight: 800;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  color: var(--accent);
}

.chapter-title {
  margin: 4px 0 5px;
  font-size: 1.55rem;
  line-height: 1.22;
}

.spec-strip {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(185px, 1fr));
  gap: 8px 12px;
  background: var(--spec-bg);
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 12px 15px;
  margin: 12px 0 14px;
  font-size: 0.84rem;
}

.identity-callout {
  background: var(--spec-bg);
  border-inline-start: 4px solid #6366f1;
  border-radius: 0 10px 10px 0;
  padding: 10px 14px;
  margin-top: 12px;
  font-size: 0.88rem;
}

.crystal-chapter h3 {
  font-size: 1.13rem;
  margin: 18px 0 8px;
  padding-bottom: 4px;
  border-bottom: 1px solid var(--border);
  color: var(--accent);
}

.crystal-chapter p {
  margin: 0 0 11px;
  font-size: 0.955rem;
}

.metrics-box {
  border-inline-start: 4px solid var(--accent);
  background: var(--spec-bg);
  padding: 11px 15px;
  border-radius: 0 10px 10px 0;
  margin-top: 14px;
  font-size: 0.87rem;
}

.sweep-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(175px, 1fr));
  gap: 8px;
  margin-top: 10px;
}

.sweep-pill {
  background: var(--card);
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 7px 9px;
  font-size: 0.78rem;
  line-height: 1.38;
}

@page {
  size: letter;
  margin: 0.56in 0.55in;
}

@media print {
  :root {
    --surface: #ffffff !important;
    --card: #ffffff !important;
    --ink: #0f172a !important;
    --muted: #334155 !important;
    --border: #94a3b8 !important;
    --spec-bg: #f1f5f9 !important;
  }
  body { background: #ffffff !important; color: #0f172a !important; }
  .wrap { max-width: 100%; margin: 0; padding: 0; }
  .table-wrapper { overflow: visible !important; }
  thead, tbody th { position: static !important; }
  .hero-cover {
    -webkit-print-color-adjust: exact;
    print-color-adjust: exact;
    break-after: page;
  }
  .taxonomy-section {
    break-after: page;
  }
  .toc-section {
    break-after: page;
  }
  /* Guarantee every single one of the 32 crystals starts on a fresh page and spans 2 to 3 pages */
  .crystal-chapter {
    break-before: page;
    border: none;
    padding: 2px 0;
    margin: 0;
  }
  .section-page-2 {
    break-before: page;
    padding-top: 6px;
  }
  svg {
    -webkit-print-color-adjust: exact;
    print-color-adjust: exact;
  }
}
"""


def build_compendium_html(campaign_data: Dict[str, Any]) -> str:
    cover_img_tag = ""
    if COVER_IMAGE_PATH.exists():
        rel_src = "../../assets/generated_art/crystal_compendium_cover.webp"
        cover_img_tag = f'<img src="{rel_src}" alt="AI Horde Generated Faceted Crystal Lattice &amp; Coherent Light Cover Art" class="hero-art">'

    tax_rows = []
    for sys_name, axes, groups, sig, ex in SEVEN_SYSTEMS_TAXONOMY:
        tax_rows.append(
            f"<tr>"
            f"<th>{html.escape(sys_name)}</th>"
            f"<td><code>{html.escape(axes)}</code></td>"
            f"<td>{html.escape(groups)}</td>"
            f"<td>{html.escape(sig)}</td>"
            f"<td>{html.escape(ex)}</td>"
            f"</tr>"
        )

    rows = []
    chapters = []
    for item in campaign_data["catalog"]:
        cid = item["id"]
        cutoff_str = f"{item['absorption_edge_nm']} nm" if item["absorption_edge_nm"] else "T_c = 93 K (0 Ω)"
        metrics_pairs = " &nbsp;·&nbsp; ".join(
            f"<strong>{html.escape(k)}:</strong> <code>{html.escape(str(v))}</code>"
            for k, v in item["computed_metrics"].items()
        )
        rows.append(
            f"<tr>"
            f"<th><a href=\"#{html.escape(cid)}\" style=\"color:inherit;text-decoration:none;\">{html.escape(cid)} · {html.escape(item['name'])}</a></th>"
            f"<td><code>{html.escape(item['formula'])}</code><br><span style=\"color:var(--muted);font-size:0.78rem;\">{html.escape(item['system'])}</span></td>"
            f"<td>{item['bandgap_eV']} eV<br><span style=\"color:var(--muted);font-size:0.78rem;\">({html.escape(cutoff_str)})</span></td>"
            f"<td>σ: {html.escape(str(item['sigma_S_m']))}<br>κ: {item['kappa_W_mK']} W/m·K</td>"
            f"<td>{html.escape(item['category'])}</td>"
            f"</tr>"
        )

        svg_block = render_crystal_svg(item)
        _, _, _, sym_rule = MODE_TRANSDUCTION_LABELS.get(item["mode"], ("", "", "", ""))

        sec1_ps = "".join(f"<p>{html.escape(p)}</p>" for p in item["what_it_is"])
        sec2_ps = "".join(f"<p>{html.escape(p)}</p>" for p in item["how_it_conducts"])
        sec3_ps = "".join(f"<p>{html.escape(p)}</p>" for p in item["energy_and_light"])

        sweep_cards = "".join(
            f'<div class="sweep-pill"><strong>{html.escape(s["regime"])}</strong><br>'
            f'{html.escape(s["primary_output"])}<br>'
            f'<span style="color:var(--muted);">{html.escape(s["secondary_output"])}</span></div>'
            for s in item["parametric_sweep"]
        )

        chapters.append(f"""
        <article class="crystal-chapter" id="{html.escape(cid)}">
          <div class="chapter-head">
            <div class="chapter-id">{html.escape(cid)} · {html.escape(item['system'])} · {html.escape(item['space_group'])}</div>
            <h2 class="chapter-title">{html.escape(item['name'])} (<code>{html.escape(item['formula'])}</code>)</h2>
            <div style="color:var(--muted);font-weight:600;font-size:0.96rem;">{html.escape(item['category'])}</div>
          </div>

          <div class="spec-strip">
            <div><strong>Bandgap (E<sub>g</sub>):</strong> {item['bandgap_eV']} eV ({html.escape(cutoff_str)})</div>
            <div><strong>Electrical / Ionic (σ):</strong> {html.escape(str(item['sigma_S_m']))}</div>
            <div><strong>Phonon Thermal (κ):</strong> {item['kappa_W_mK']} W/m·K</div>
            <div><strong>Permittivity (ε<sub>r</sub>):</strong> {item['eps_r']} · <strong>Density:</strong> {item['density']} g/cm³ · <strong>Mohs:</strong> {item['mohs']}</div>
            <div style="grid-column: 1 / -1;"><strong>Geological Origin &amp; Synthetic Crystal Growth:</strong> {html.escape(item['growth'])}</div>
          </div>

          {svg_block}

          <h3>Section I — What It Is: Atomic Lattice, Symmetry &amp; Crystal Growth</h3>
          {sec1_ps}
          <div class="identity-callout">
            <strong>Symmetry-to-Physics Rule ({html.escape(item['system'])}):</strong> {html.escape(sym_rule)}
          </div>

          <div class="section-page-2">
            <h3>Section II — How It Conducts: Electrons, Holes, Ions, Phonons, Spins &amp; Photons</h3>
            {sec2_ps}

            <h3>Section III — Overall Functions &amp; Possibilities as Energy or Light Sources</h3>
            {sec3_ps}

            <div class="metrics-box">
              <strong>DAXDA Solid-State Campaign Quantitative Benchmarks ({html.escape(cid)}):</strong><br>
              {metrics_pairs}
              <div style="margin-top:8px;font-weight:700;">5-Regime Parametric Operating Envelope:</div>
              <div class="sweep-grid">{sweep_cards}</div>
            </div>
          </div>
        </article>
        """)

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>DAXDA 32-Crystal Solid-State Physics Compendium — All 7 Crystal Systems, Energy &amp; Light</title>
  <style>{CSS_COMPENDIUM}</style>
</head>
<body>
  <main class="wrap">
    <header class="hero-cover">
      <div>
        <span class="badge">Weekend Science Campaign</span>
        <span class="badge">32 Crystals · All 7 Bravais Systems</span>
        <span class="badge">2–3 Pages Per Crystal · 160 States</span>
        <h1>The 32-Crystal Solid-State Physics Compendium: Symmetry, Conduction, Energy &amp; Light</h1>
        <p style="color:#cbd5e1;font-size:1.0rem;margin:0 0 14px;">
          An exhaustive, plain-English + quantitative encyclopedia spanning all <strong>7 crystal systems</strong> and <strong>32 natural &amp; synthetic functional crystals</strong>—explaining what each crystal is at the atomic level, how it conducts electrons, ions, Cooper pairs, magnons, phonons, and photons, and its real possibilities as an energy harvester, converter, battery, or coherent light source.
        </p>
        <div style="font-size:0.84rem;color:#94a3b8;">
          <strong>First &amp; Second Law Invariant:</strong> Crystals never create over-unity energy from nothing; instead, their periodic atomic symmetry makes them humanity's highest-efficiency transducers of sunlight, mechanical strain, heat gradients, nuclear decay, chemical potential, and laser light.<br>
          <strong>Campaign Receipt SHA-256:</strong> <code>{campaign_data['receipt_sha256'][:32]}...</code>
        </div>
      </div>
      <div>{cover_img_tag}</div>
    </header>

    <section class="taxonomy-section">
      <h2 style="margin-top:0;">Section 0 — Complete Taxonomy of the 7 Crystal Systems &amp; 32 Point Groups</h2>
      <p style="color:var(--muted);margin-top:4px;">
        Why are there far more than 10 functional crystals? Because three-dimensional periodic space admits <strong>7 crystal systems</strong>, <strong>14 Bravais lattices</strong>, <strong>32 crystallographic point groups</strong>, and <strong>230 space groups</strong>—crossed with 4 fundamental bonding types (covalent, ionic, metallic/polaronic, and van der Waals molecular). Whether a crystal possesses or lacks an <em>inversion center</em> determines which physical energy-conversion laws nature allows inside it!
      </p>
      {render_taxonomy_svg()}
      <div tabindex="0" role="region" aria-labelledby="taxonomy-table-cap" class="table-wrapper">
        <table style="--label-2:'Axes & Angles'; --label-3:'Lattices & Groups'; --label-4:'Physics Signature'; --label-5:'Exemplars';">
          <caption id="taxonomy-table-cap" style="text-align:left;padding:10px 12px;font-weight:800;">The 7 Bravais Crystal Systems — Geometric Constraints &amp; Representative Functional Crystals</caption>
          <thead>
            <tr>
              <th>Crystal System</th>
              <th>Unit-Cell Constraints</th>
              <th>Lattices &amp; Point Groups</th>
              <th>Solid-State Physics Signature</th>
              <th>Compendium Exemplars (CRYS-01..32)</th>
            </tr>
          </thead>
          <tbody>
            {''.join(tax_rows)}
          </tbody>
        </table>
      </div>
    </section>

    <section class="toc-section">
      <h2 style="margin-top:0;">Master Comparison Matrix — All 32 Functional Crystals</h2>
      <div tabindex="0" role="region" aria-labelledby="crystal-matrix-cap" class="table-wrapper">
        <table style="--label-2:'Formula & System'; --label-3:'Bandgap'; --label-4:'Conduction'; --label-5:'Primary Function';">
          <caption id="crystal-matrix-cap" style="text-align:left;padding:10px 12px;font-weight:800;">32-Crystal Bandgap, Charge/Ion/Phonon Conduction &amp; Energy/Light Transduction Matrix</caption>
          <thead>
            <tr>
              <th>Crystal (ID &amp; Name)</th>
              <th>Formula &amp; System</th>
              <th>Bandgap (Edge)</th>
              <th>Electrical / Thermal</th>
              <th>Primary Energy or Light Function</th>
            </tr>
          </thead>
          <tbody>
            {''.join(rows)}
          </tbody>
        </table>
      </div>
    </section>

    {''.join(chapters)}
  </main>
</body>
</html>
"""


def main() -> None:
    DOCS_CRYSTALS_DIR.mkdir(parents=True, exist_ok=True)
    PDF_OUT_DIR.mkdir(parents=True, exist_ok=True)

    campaign_data = json.loads(CAMPAIGN_JSON.read_text())
    md_path = DOCS_CRYSTALS_DIR / "CRYSTAL_ENERGY_AND_LIGHT_COMPENDIUM.md"
    html_path = DOCS_CRYSTALS_DIR / "CRYSTAL_ENERGY_AND_LIGHT_COMPENDIUM.html"

    md_path.write_text(build_compendium_markdown(campaign_data))
    html_path.write_text(build_compendium_html(campaign_data))
    print(f"Generated 32-Crystal Markdown Compendium: {md_path} ({md_path.stat().st_size:,} bytes)")
    print(f"Generated 32-Crystal HTML Compendium:     {html_path} ({html_path.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
