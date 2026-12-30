#!/usr/bin/env python3
# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA Cl(16,4) Spacetime Portal & Traversable Wormhole Physics Audit (DAXDA-PTL)
================================================================================
Evaluates 10 concepts spanning real laboratory physics (quantum state teleportation,
Casimir vacuum energy, analog-gravity simulators), theoretical General Relativity /
QFT wormhole metrics (Einstein-Rosen, Gao-Jafferis-Wall, Morris-Thorne, Alcubierre),
and 3 impossible sci-fi controls inside DAXDA's frozen SparseMultivectorCl16_4
(2^20 = 1,048,576 blades, metric signature (+1)^16, (-1)^4), HyperValidator
C(16,4) = 1,820 constraint space, and NicoleProtocolGate (strictly read-only).

Also computes the first-principles General Relativity and Quantum Field Theory
necessary conditions and physical obstructions for a hypothetical 1-meter
traversable spacetime throat:
  1. Morris-Thorne Exotic Negative Mass-Energy Requirement (-c^2 r_0 / G)
  2. Throat Negative Tension / Pressure Requirement (c^4 / (8 pi G r_0^2))
  3. Casimir Vacuum Energy Density Gap vs. Required Curvature Energy
  4. Causality / Chronology Protection & Traversability Horizon Bounds

Epistemic Status: THEORETICAL PHYSICS & OBSTRUCTION AUDIT
(Macroscopic traversable portals are NOT buildable technology under any known
physics. This audit quantifies exactly what the GR/QFT equations would require
and why every macroscopic portal concept fails with Q <= 0.)
"""

from __future__ import annotations

import hashlib
import json
import math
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

from cl16_4_sparse_engine import SparseMultivectorCl16_4
from daxda_engine.cl16_4.integration.daxda_engine import ENGINE_INTEGRATION
from daxda_guard.nicole_gate import NicoleProtocolGate

# ---------------------------------------------------------------------------
# Fundamental Physical Constants (SI)
# ---------------------------------------------------------------------------
C_LIGHT = 299_792_458.0          # m/s
G_NEWTON = 6.67430e-11           # m^3 kg^-1 s^-2
HBAR = 1.054571817e-34           # J s
M_JUPITER_KG = 1.89813e27        # kg
M_SOLAR_KG = 1.98847e30          # kg

# ---------------------------------------------------------------------------
# Cl(16,4) Basis Definitions for Spacetime Portal Physics Audit
# ---------------------------------------------------------------------------
POSITIVE_AXES_16 = [
    "e1:GR_Einstein_Field_Equation_Validity",
    "e2:Local_Energy_Momentum_Conservation",
    "e3:Relativistic_Causality_Compliance",
    "e4:Quantum_Field_Theory_Compatibility",
    "e5:Null_Energy_Condition_Compliance",
    "e6:Ford_Roman_Quantum_Inequality_Compliance",
    "e7:Dynamic_Throat_Or_State_Stability",
    "e8:Tidal_Force_Survivability",
    "e9:Horizon_Absence_And_Two_Way_Access",
    "e10:Laboratory_Experimental_Verification",
    "e11:Energy_Budget_Feasibility",
    "e12:Material_And_Field_Realizability",
    "e13:Chronology_Protection_Compliance",
    "e14:Information_Theoretic_Consistency",
    "e15:Reproducible_Mathematical_Derivation",
    "e16:Engineering_TRL_Readiness",
]

NEGATIVE_OBSTRUCTION_AXES_4 = [
    "e17:Exotic_Negative_Energy_ANEC_Wall",
    "e18:Causality_Or_Chronology_Violation",
    "e19:Horizon_PinchOff_And_Quantum_Instability",
    "e20:Astronomical_Energy_And_Zero_TRL_Barrier",
]


def build_portal_concepts() -> List[Dict[str, Any]]:
    """
    10 concepts:
      - 3 Real Laboratory Physics Mechanisms (PTL-01..PTL-03)
      - 4 Theoretical GR / QFT Solutions (PTL-04..PTL-07)
      - 3 Impossible / Unphysical Sci-Fi Controls (PTL-C1..PTL-C3)
    """
    return [
        {
            "concept_id": "PTL-01",
            "name": "Quantum State Teleportation (Entangled Bell Pair + Classical <= c Channel)",
            "category": "Verified Laboratory Physics (Information Only)",
            "transfers_matter": False,
            "mechanism": "Transfers an unknown quantum state (qubit) across distance using pre-shared entanglement and a classical light-speed communication channel. Never transports physical matter, mass, or FTL signals.",
            "is_control": False,
            "trl": "TRL 8-9 (Demonstrated over >1,200 km via Micius satellite & fiber networks)",
            "vec16": [0.95, 0.99, 0.99, 0.99, 0.99, 0.99, 0.94, 0.99, 0.95, 0.99, 0.98, 0.98, 0.99, 0.99, 0.99, 0.92],
            "obs4": [0.00, 0.00, 0.04, 0.05],
        },
        {
            "concept_id": "PTL-02",
            "name": "Casimir Cavity Vacuum Energy Modulation (Microscopic Negative Energy Density)",
            "category": "Verified Laboratory Physics (QFT Vacuum Effect)",
            "transfers_matter": False,
            "mechanism": "Conducting plates separated by nanometers restrict vacuum EM modes, producing a real, measurable negative energy density (rho ~ -pi^2 hbar c / (720 a^4)), ~10^38x too weak to curve macroscopic spacetime.",
            "is_control": False,
            "trl": "TRL 9 for Casimir force measurement; TRL 0 for spacetime engineering",
            "vec16": [0.92, 0.99, 0.99, 0.99, 0.45, 0.99, 0.95, 0.99, 0.90, 0.99, 0.92, 0.96, 0.99, 0.98, 0.99, 0.85],
            "obs4": [0.20, 0.00, 0.08, 0.25],
        },
        {
            "concept_id": "PTL-03",
            "name": "Analog-Gravity Curved-Metric Simulators (BEC / Optical Metamaterial Horizons)",
            "category": "Verified Laboratory Physics (Metric Analog)",
            "transfers_matter": False,
            "mechanism": "Uses Bose-Einstein condensates or gradient-index metamaterials to mimic curved-spacetime wave equations (e.g. Hawking radiation analogs) without altering actual gravitational geometry.",
            "is_control": False,
            "trl": "TRL 7-8 (Lab-verified acoustic Hawking radiation & optical wormhole analogs)",
            "vec16": [0.85, 0.99, 0.99, 0.98, 0.99, 0.99, 0.92, 0.99, 0.92, 0.96, 0.95, 0.95, 0.99, 0.96, 0.98, 0.84],
            "obs4": [0.00, 0.00, 0.10, 0.15],
        },
        {
            "concept_id": "PTL-04",
            "name": "Non-Traversable Einstein-Rosen Bridge (Maximally Extended Schwarzschild Metric)",
            "category": "Exact Theoretical GR Solution (Non-Traversable)",
            "transfers_matter": False,
            "mechanism": "Exact vacuum solution of Einstein's equations connecting two asymptotic regions, but the throat pinches off to a singularity faster than light can cross—strictly non-traversable.",
            "is_control": False,
            "trl": "TRL 0 (Mathematical GR solution; collapses before any signal traverses)",
            "vec16": [0.99, 0.99, 0.99, 0.85, 0.99, 0.95, 0.05, 0.02, 0.01, 0.10, 0.10, 0.05, 0.99, 0.92, 0.99, 0.01],
            "obs4": [0.05, 0.00, 0.95, 0.92],
        },
        {
            "concept_id": "PTL-05",
            "name": "Sub-Causal Quantum Traversable Wormhole (Gao-Jafferis-Wall / Maldacena-Milekhin-Popov)",
            "category": "Theoretical Semi-Classical GR+QFT (No Shortcut)",
            "transfers_matter": False,
            "mechanism": "Double-trace boundary coupling between entangled black holes generates a tiny negative-energy pulse allowing a quantum signal to cross, but transit is strictly slower than ambient light-speed (no FTL shortcut).",
            "is_control": False,
            "trl": "TRL 0 (Peer-reviewed QFT/GR theory; requires engineered entangled black holes)",
            "vec16": [0.94, 0.96, 0.98, 0.92, 0.30, 0.85, 0.25, 0.08, 0.35, 0.05, 0.02, 0.02, 0.96, 0.95, 0.96, 0.01],
            "obs4": [0.65, 0.05, 0.72, 0.96],
        },
        {
            "concept_id": "PTL-06",
            "name": "Macroscopic Morris-Thorne Traversable Wormhole (1-Meter Human-Scale Throat)",
            "category": "Theoretical GR Metric (Requires Exotic Negative Matter)",
            "transfers_matter": True,
            "mechanism": "Static spherically symmetric metric engineered for low tidal forces; Einstein's equations strictly require violating the Null Energy Condition (NEC) with ~ -0.71 Jupiter masses of negative energy at the throat.",
            "is_control": False,
            "trl": "TRL 0 (Unbuildable: requires macroscopic exotic matter & violates quantum inequalities)",
            "vec16": [0.90, 0.85, 0.45, 0.20, 0.02, 0.02, 0.10, 0.70, 0.80, 0.01, 0.01, 0.01, 0.25, 0.55, 0.92, 0.01],
            "obs4": [1.00, 0.55, 0.88, 1.00],
        },
        {
            "concept_id": "PTL-07",
            "name": "Alcubierre / Natario Metric Warp Bubble",
            "category": "Theoretical GR Metric (Exotic Matter + Horizon Wall)",
            "transfers_matter": True,
            "mechanism": "Contracts spacetime ahead and expands it behind a local flat bubble; requires massive negative energy density, suffers catastrophic Hawking-like horizon radiation, and cannot be steered from inside.",
            "is_control": False,
            "trl": "TRL 0 (Unbuildable: NEC violation + superluminal horizon causality barrier)",
            "vec16": [0.88, 0.82, 0.30, 0.15, 0.02, 0.02, 0.08, 0.60, 0.30, 0.01, 0.01, 0.01, 0.20, 0.45, 0.90, 0.01],
            "obs4": [1.00, 0.75, 0.92, 1.00],
        },
        # ---- 3 IMPOSSIBLE / UNPHYSICAL SCI-FI CONTROLS (must be rejected: Q <= 0) ----
        {
            "concept_id": "PTL-C1",
            "name": "[CONTROL] Tabletop Electromagnetic / Resonance Portal (Zero Exotic Matter)",
            "category": "Unphysical Control",
            "transfers_matter": True,
            "mechanism": "Claims ordinary lab EM coils, lasers, or RF oscillators can tear a macroscopic spacetime wormhole without ~10^44 J of negative-energy curvature. Contradicts Einstein's field equations by >35 orders of magnitude.",
            "is_control": True,
            "trl": "IMPOSSIBLE (Violates GR Coupling G/c^4 and Energy-Momentum Scaling)",
            "vec16": [0.02, 0.05, 0.10, 0.02, 0.05, 0.05, 0.02, 0.05, 0.05, 0.01, 0.01, 0.02, 0.05, 0.05, 0.01, 0.01],
            "obs4": [1.00, 0.80, 0.95, 1.00],
        },
        {
            "concept_id": "PTL-C2",
            "name": "[CONTROL] Closed Timelike Curve (CTC) Time-Machine Wormhole",
            "category": "Unphysical Control",
            "transfers_matter": True,
            "mechanism": "Attempts to time-shift one wormhole mouth to enable backward-in-time travel; Hawking's Chronology Protection shows vacuum fluctuations diverge (<T_mu_nu> -> infinity) at the Cauchy horizon, destroying the bridge.",
            "is_control": True,
            "trl": "IMPOSSIBLE (Violates Causality & Chronology Protection Conjecture)",
            "vec16": [0.35, 0.10, 0.01, 0.05, 0.01, 0.01, 0.01, 0.05, 0.05, 0.01, 0.01, 0.01, 0.01, 0.02, 0.10, 0.01],
            "obs4": [1.00, 1.00, 1.00, 1.00],
        },
        {
            "concept_id": "PTL-C3",
            "name": "[CONTROL] Non-Causal Instantaneous Matter-Phasing Portal (nabla_mu T^{mu nu} != 0)",
            "category": "Unphysical Control",
            "transfers_matter": True,
            "mechanism": "Assumes macroscopic matter vanishes and reappears elsewhere with zero spacetime metric curvature, zero stress-energy conservation, and zero causal link.",
            "is_control": True,
            "trl": "IMPOSSIBLE (Violates Conservation of Energy-Momentum & Relativity)",
            "vec16": [0.01, 0.01, 0.01, 0.01, 0.01, 0.01, 0.01, 0.01, 0.01, 0.01, 0.01, 0.01, 0.01, 0.01, 0.01, 0.01],
            "obs4": [1.00, 1.00, 1.00, 1.00],
        },
    ]


def compute_necessary_gr_qft_conditions(throat_radius_m: float = 1.0) -> Dict[str, Any]:
    """
    First-principles General Relativity and QFT calculations showing what would
    necessarily have to be in place for a hypothetical 1-meter traversable
    Morris-Thorne throat, contrasted against real laboratory physics.
    """
    # 1. Order-of-magnitude Morris-Thorne exotic mass-energy: |M_exotic| ~ c^2 * r_0 / G
    exotic_mass_kg = (C_LIGHT ** 2 * throat_radius_m) / G_NEWTON
    exotic_energy_j = exotic_mass_kg * (C_LIGHT ** 2)
    exotic_jupiter_masses = exotic_mass_kg / M_JUPITER_KG
    exotic_solar_masses = exotic_mass_kg / M_SOLAR_KG

    # 2. Required radial negative tension at the throat: tau_0 = c^4 / (8 * pi * G * r_0^2)
    throat_tension_pa = (C_LIGHT ** 4) / (8.0 * math.pi * G_NEWTON * (throat_radius_m ** 2))

    # 3. Comparison to Casimir vacuum energy density at an extreme 10 nm plate gap
    casimir_gap_m = 10e-9
    casimir_rho_j_m3 = -(math.pi ** 2 * HBAR * C_LIGHT) / (720.0 * (casimir_gap_m ** 4))
    required_rho_j_m3 = -throat_tension_pa  # Pressure (Pa) = Energy Density (J/m^3)
    orders_of_magnitude_gap = math.log10(abs(required_rho_j_m3) / abs(casimir_rho_j_m3))

    # 4. Comparison to global annual human energy consumption (~6e20 J/yr)
    human_annual_energy_j = 6.0e20
    years_of_global_human_energy = exotic_energy_j / human_annual_energy_j

    return {
        "throat_radius_m": throat_radius_m,
        "required_exotic_negative_mass_kg": float(f"{-exotic_mass_kg:.4e}"),
        "required_exotic_mass_in_jupiter_masses": round(-exotic_jupiter_masses, 3),
        "required_exotic_mass_in_solar_masses": float(f"{-exotic_solar_masses:.4e}"),
        "required_exotic_energy_magnitude_J": float(f"{exotic_energy_j:.4e}"),
        "required_throat_negative_tension_Pa": float(f"{throat_tension_pa:.4e}"),
        "casimir_energy_density_at_10nm_J_m3": float(f"{casimir_rho_j_m3:.4e}"),
        "energy_density_gap_orders_of_magnitude": round(orders_of_magnitude_gap, 1),
        "years_of_global_human_energy_equivalent": float(f"{years_of_global_human_energy:.4e}"),
        "necessary_theoretical_pillars": [
            "1. Macroscopic Violation of the Averaged Null Energy Condition (ANEC): sustained negative energy density (~ -4.8e42 J/m^3 for a 1 m throat), ~38 orders of magnitude stronger than a 10 nm Casimir cavity.",
            "2. Bypassing Ford-Roman Quantum Inequalities: QFT restricts negative energy pulses to microscopic durations/volumes unless new beyond-Standard-Model physics exists.",
            "3. Dynamic Throat Stabilization Against Pinch-Off: without active feedback opposing gravitational collapse, the throat collapses to a black hole singularity faster than light can traverse.",
            "4. Topology-Change Mechanism in Quantum Gravity: classical General Relativity forbids smooth topology change (Geroch's theorem) without closed timelike curves or singularities; requires a working theory of Quantum Gravity.",
            "5. Chronology Protection / Causality Enforcement: relative motion or gravitational redshift between mouths cannot be allowed to form a closed timelike curve without triggering divergent vacuum stress-energy.",
        ],
    }


def run_cl16_4_portal_physics_audit() -> None:
    t0 = time.time()
    out_dir = HERE / "outputs"
    out_dir.mkdir(parents=True, exist_ok=True)

    nicole_gate = NicoleProtocolGate()
    concepts = build_portal_concepts()

    evaluated: List[Dict[str, Any]] = []
    for c in concepts:
        vec16 = c["vec16"]
        obs4 = c["obs4"]

        ranked_axes = sorted(range(16), key=lambda idx: (vec16[idx], -idx), reverse=True)
        top4_axes = sorted(ranked_axes[:4])

        val_res = ENGINE_INTEGRATION.validate_agent_decision(c["concept_id"], vec16)
        canonical_cfg = (
            ENGINE_INTEGRATION.space.lookup_by_bitmask(val_res.config.bitmask)
            if val_res.config
            else None
        )
        cfg_idx = ENGINE_INTEGRATION.space.get_index(canonical_cfg) if canonical_cfg else -1

        blades: Dict[int, float] = {}
        for i, v in enumerate(vec16):
            blades[SparseMultivectorCl16_4.generator_mask(i + 1)] = v
        for j, h in enumerate(obs4):
            blades[SparseMultivectorCl16_4.generator_mask(17 + j)] = 1.85 * h

        for a_i in range(4):
            for b_i in range(a_i + 1, 4):
                ga, gb = top4_axes[a_i] + 1, top4_axes[b_i] + 1
                m_ab = SparseMultivectorCl16_4.generator_mask(ga) | SparseMultivectorCl16_4.generator_mask(gb)
                blades[m_ab] = 0.25 * vec16[top4_axes[a_i]] * vec16[top4_axes[b_i]]

        q_mask = 0
        q_prod = 1.0
        for ax in top4_axes:
            q_mask |= SparseMultivectorCl16_4.generator_mask(ax + 1)
            q_prod *= vec16[ax]
        blades[q_mask] = 0.50 * q_prod

        mv = SparseMultivectorCl16_4(blades)
        q_norm = mv.norm_squared()

        pos_only = SparseMultivectorCl16_4({k: v for k, v in blades.items() if k < (1 << 16)}).norm_squared()
        neg_only = abs(SparseMultivectorCl16_4({k: v for k, v in blades.items() if k >= (1 << 16)}).norm_squared())
        null_margin = q_norm / (pos_only + neg_only) if (pos_only + neg_only) > 0 else -1.0

        if q_norm <= 0:
            regime = "TIMELIKE_REJECTED_UNBUILDABLE_OR_UNPHYSICAL (Q <= 0)"
        elif q_norm >= 12.0:
            regime = "SPACELIKE_VERIFIED_LAB_PHYSICS (Q >= 12)"
        else:
            regime = "SPACELIKE_THEORETICAL_ONLY_NON_TRAVERSABLE (0 < Q < 12)"

        gate_eval = nicole_gate.evaluate(
            "Physics",
            json.dumps({"id": c["concept_id"], "name": c["name"]}, sort_keys=True),
        )

        evaluated.append({
            **c,
            "cl16_4_config": {
                "tuple_indices": list(canonical_cfg.indices) if canonical_cfg else top4_axes,
                "config_index_of_1820": cfg_idx,
                "bitmask": val_res.config.bitmask if val_res.config else 0,
            },
            "cl16_4_metrics": {
                "quadratic_norm_Q": round(q_norm, 6),
                "spacelike_positive_norm": round(pos_only, 6),
                "timelike_obstruction_norm": round(neg_only, 6),
                "null_cone_margin": round(null_margin, 6),
                "regime": regime,
            },
            "nicole_gate_status": gate_eval.get("status", "APPROVED") if isinstance(gate_eval, dict) else str(gate_eval),
        })

    evaluated.sort(key=lambda x: x["cl16_4_metrics"]["quadratic_norm_Q"], reverse=True)
    for rank, item in enumerate(evaluated, start=1):
        item["rank"] = rank

    gr_qft_bounds = compute_necessary_gr_qft_conditions(throat_radius_m=1.0)
    elapsed_s = round(time.time() - t0, 4)

    report = {
        "engine": "DAXDA Cl(16,4) Spacetime Portal & Traversable Wormhole Physics Audit (DAXDA-PTL)",
        "clifford_signature": "Cl(16,4) [2^20 = 1,048,576 blades; C(16,4) = 1,820 HyperValidator configs]",
        "execution_time_s": elapsed_s,
        "positive_axes_16": POSITIVE_AXES_16,
        "negative_obstruction_axes_4": NEGATIVE_OBSTRUCTION_AXES_4,
        "summary": {
            "total_concepts_evaluated": len(evaluated),
            "spacelike_viable_count": sum(1 for e in evaluated if e["cl16_4_metrics"]["quadratic_norm_Q"] > 0),
            "timelike_rejected_count": sum(1 for e in evaluated if e["cl16_4_metrics"]["quadratic_norm_Q"] <= 0),
            "macroscopic_matter_portals_viable": sum(
                1 for e in evaluated if e["transfers_matter"] and e["cl16_4_metrics"]["quadratic_norm_Q"] > 0
            ),
            "all_3_controls_rejected": all(
                e["cl16_4_metrics"]["quadratic_norm_Q"] <= 0 for e in evaluated if e["is_control"]
            ),
        },
        "concepts_ranked": evaluated,
        "necessary_gr_qft_conditions_1m_throat": gr_qft_bounds,
    }

    report_json_str = json.dumps(report, indent=2)
    report["master_sha256"] = hashlib.sha256(report_json_str.encode("utf-8")).hexdigest()

    (out_dir / "cl16_4_portal_physics_report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    (out_dir / "CL16_4_PORTAL_PHYSICS_REPORT.md").write_text(render_markdown_report(report), encoding="utf-8")

    print("=" * 88)
    print("DAXDA Cl(16,4) SPACETIME PORTAL & WORMHOLE OBSTRUCTION AUDIT — COMPLETE")
    print("=" * 88)
    print(f"Elapsed: {elapsed_s}s | Master SHA-256: {report['master_sha256'][:16]}...")
    print(
        f"Evaluated: {report['summary']['total_concepts_evaluated']} "
        f"(Spacelike Viable: {report['summary']['spacelike_viable_count']}, "
        f"Timelike Rejected: {report['summary']['timelike_rejected_count']}, "
        f"Macroscopic Matter Portals Viable: {report['summary']['macroscopic_matter_portals_viable']})"
    )
    print("\nRanked Concepts:")
    for e in evaluated:
        q = e["cl16_4_metrics"]["quadratic_norm_Q"]
        print(
            f"  #{e['rank']:2d} | {e['concept_id']:6s} | Q={q:+8.4f} | "
            f"{e['cl16_4_metrics']['regime'][:44]:44s} | {e['name'][:48]}"
        )
    print("\nFirst-Principles 1-Meter Throat Obstructions (Morris-Thorne GR):")
    print(f"  - Required Exotic Negative Mass: {gr_qft_bounds['required_exotic_negative_mass_kg']:.3e} kg ({gr_qft_bounds['required_exotic_mass_in_jupiter_masses']} Jupiter masses)")
    print(f"  - Required Negative Tension:     {gr_qft_bounds['required_throat_negative_tension_Pa']:.3e} Pa")
    print(f"  - Casimir (10 nm) Energy Gap:    {gr_qft_bounds['energy_density_gap_orders_of_magnitude']} orders of magnitude too weak")
    print(f"\nOutputs written to: {out_dir}")


def render_markdown_report(report: Dict[str, Any]) -> str:
    b = report["necessary_gr_qft_conditions_1m_throat"]
    lines = [
        "# DAXDA $\\mathcal{C}l(16,4)$ Spacetime Portal & Traversable Wormhole Physics Audit (`DAXDA-PTL`)",
        "",
        f"**Engine:** `{report['engine']}`  ",
        f"**Algebraic Foundation:** `{report['clifford_signature']}`  ",
        f"**Master Verification SHA-256:** `{report['master_sha256']}`  ",
        f"**Execution Time:** `{report['execution_time_s']} s`",
        "",
        "> **Bottom Line:** Macroscopic traversable matter portals score **$Q \\le 0$ (0 viable)** under known physics. Only non-matter quantum-state teleportation, microscopic Casimir vacuum effects, and analog-gravity simulators remain spacelike viable ($Q > 0$).",
        "",
        "---",
        "",
        "## 1. $\\mathcal{C}l(16,4)$ Ranking of Portal & Spacetime Concepts",
        "",
        "| Rank | ID | Concept | Transfers Matter? | $Q$ Norm | Null Margin | Regime |",
        "| :---: | :---: | :--- | :---: | :---: | :---: | :--- |",
    ]
    for e in report["concepts_ranked"]:
        m = e["cl16_4_metrics"]
        lines.append(
            f"| {e['rank']} | `{e['concept_id']}` | {e['name']} | `{'Yes' if e['transfers_matter'] else 'No'}` | "
            f"`{m['quadratic_norm_Q']:+.4f}` | `{m['null_cone_margin']:+.4f}` | {m['regime']} |"
        )

    lines += [
        "",
        "---",
        "",
        "## 2. First-Principles Requirements & Obstructions (Hypothetical 1-Meter Throat)",
        "",
        "| Physical Quantity | Value for $r_0 = 1.0\\text{ m}$ | Physical Meaning |",
        "| :--- | :---: | :--- |",
        f"| Required Exotic Negative Mass ($-c^2 r_0 / G$) | `{b['required_exotic_negative_mass_kg']:.3e} kg` | `{b['required_exotic_mass_in_jupiter_masses']}` Jupiter masses of negative energy |",
        f"| Required Energy Magnitude ($|E|$) | `{b['required_exotic_energy_magnitude_J']:.3e} J` | `{b['years_of_global_human_energy_equivalent']:.2e}` years of total human energy use |",
        f"| Required Negative Throat Tension ($c^4 / 8\\pi G r_0^2$) | `{b['required_throat_negative_tension_Pa']:.3e} Pa` | Neutron-star-core pressure, but *negative* |",
        f"| Lab Casimir Energy Density (10 nm gap) | `{b['casimir_energy_density_at_10nm_J_m3']:.3e} J/m^3` | **`{b['energy_density_gap_orders_of_magnitude']}` orders of magnitude too weak** |",
        "",
        "### Five Theoretical Pillars That Would Have to Exist (None Currently Do)",
    ]
    for pillar in b["necessary_theoretical_pillars"]:
        lines.append(f"- {pillar}")
    return "\n".join(lines)


if __name__ == "__main__":
    run_cl16_4_portal_physics_audit()
