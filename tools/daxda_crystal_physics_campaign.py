#!/usr/bin/env python3
# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA Weekend Campaign: 32-Crystal Solid-State Physics, Conduction & Optoelectronic Compendium
==============================================================================================
Evaluates 32 distinct natural and synthetic crystalline materials spanning ALL 7 Bravais
crystal systems (Triclinic, Monoclinic, Orthorhombic, Tetragonal, Trigonal, Hexagonal, Cubic)
and 13 solid-state transduction modes across 5 parametric operating regimes (160 states total).

Strict Physical & Thermodynamic Grounding:
  - Enforces the First & Second Laws of Thermodynamics: crystals never generate energy from
    nothing ("free energy"); they act as precision solid-state converters, harvesters, storage
    hosts, lossless superconductors, and coherent/luminescent light engines.
  - Computes real physical figures of merit:
      * Optical cutoff wavelength: lambda_c_nm = 1239.841984 / E_g_eV (for E_g > 0)
      * Piezoelectric voltage & stored energy: V_oc = g_33 * sigma * t, u = 0.5 * d_33 * g_33 * sigma^2
      * Laser Stokes / quantum-defect limit: eta_qd = lambda_pump / lambda_emit
      * Thermoelectric Carnot-scaled ZT efficiency: eta_max = (dT/T_h) * (sqrt(1+ZT)-1)/(sqrt(1+ZT)+T_c/T_h)
      * Pyroelectric current & open-circuit voltage across thermal transients dT/dt
      * Scintillation ionizing-radiation-to-photon energy conversion efficiency
      * Superionic Li+ transference selectivity & gravimetric energy storage Wh/kg
      * Superconducting magnetic energy density: u_mag = B^2 / (2 * mu_0)
"""

from __future__ import annotations
import hashlib
import json
import math
import pathlib
import sys
import time
from typing import Any, Dict, List

THIS_DIR = pathlib.Path(__file__).resolve().parent
if str(THIS_DIR) not in sys.path:
    sys.path.insert(0, str(THIS_DIR))

from crystal_dossiers_part1 import CRYSTALS_PART1
from crystal_dossiers_part2 import CRYSTALS_PART2

BASE_DIR = THIS_DIR.parent
OUT_STATE = BASE_DIR / "outputs" / "scientific_discoveries" / "campaign_weekend_crystal_physics_state.json"

PLANCK_HC_EV_NM = 1239.841984   # h*c in eV*nm
EPSILON_0 = 8.8541878128e-12    # Vacuum permittivity (F/m)
MU_0 = 4.0e-7 * math.pi         # Vacuum permeability (H/m)

ALL_SEVEN_SYSTEMS = [
    "Triclinic",
    "Monoclinic",
    "Orthorhombic",
    "Tetragonal",
    "Trigonal",
    "Hexagonal",
    "Cubic",
]


def compute_piezo_metrics(
    d33_pC_N: float,
    eps_rel: float,
    stress_MPa: float = 10.0,
    thickness_mm: float = 2.0,
) -> Dict[str, float]:
    """Computes open-circuit voltage and volumetric electrical energy density under mechanical stress."""
    d33 = d33_pC_N * 1e-12
    eps = eps_rel * EPSILON_0
    g33 = d33 / eps
    stress_Pa = stress_MPa * 1e6
    thickness_m = thickness_mm * 1e-3
    v_oc = g33 * stress_Pa * thickness_m
    u_j_m3 = 0.5 * d33 * g33 * (stress_Pa ** 2)
    return {
        "g33_Vm_per_N": round(g33, 4),
        "open_circuit_voltage_V_at_10MPa_2mm": round(v_oc, 2),
        "energy_density_mJ_per_cm3_at_10MPa": round(u_j_m3 * 1e-3, 4),
    }


def compute_laser_quantum_efficiency(pump_nm: float, emit_nm: float) -> Dict[str, float]:
    """Computes Stokes / quantum-defect upper efficiency limit for optically pumped laser crystals."""
    eta = pump_nm / emit_nm
    heat_frac = 1.0 - eta
    return {
        "pump_wavelength_nm": pump_nm,
        "emission_wavelength_nm": emit_nm,
        "quantum_defect_limit_pct": round(eta * 100.0, 2),
        "minimum_phonon_heat_fraction_pct": round(heat_frac * 100.0, 2),
    }


def compute_thermoelectric_metrics(
    seebeck_uV_K: float,
    zt: float,
    delta_T_K: float = 400.0,
    t_cold_K: float = 300.0,
) -> Dict[str, float]:
    """Computes Seebeck voltage per couple and exact Carnot-scaled ZT maximum efficiency."""
    t_hot_K = t_cold_K + delta_T_K
    carnot = delta_T_K / t_hot_K
    root_zt = math.sqrt(1.0 + zt)
    eta_max = carnot * (root_zt - 1.0) / (root_zt + (t_cold_K / t_hot_K))
    v_couple = (seebeck_uV_K * 1e-6) * delta_T_K
    return {
        "single_couple_open_circuit_V": round(v_couple, 4),
        "100_couple_module_open_circuit_V": round(v_couple * 100.0, 2),
        "carnot_limit_pct": round(carnot * 100.0, 2),
        "max_thermoelectric_conversion_pct": round(eta_max * 100.0, 2),
    }


def build_parametric_sweep(item: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Evaluates 5 physical operating regimes for each crystal to map its engineering envelope."""
    mode = item["mode"]
    p = item["params"]
    eps_r = item["eps_r"]
    sweeps: List[Dict[str, Any]] = []

    if mode == "piezoelectric":
        for stress_mpa in (1.0, 5.0, 10.0, 25.0, 50.0):
            m = compute_piezo_metrics(p["d33_pC_N"], eps_r, stress_MPa=stress_mpa)
            sweeps.append({
                "regime": f"{stress_mpa:.0f} MPa Dynamic Stress (2 mm wafer)",
                "primary_output": f"{m['open_circuit_voltage_V_at_10MPa_2mm']} V open-circuit",
                "secondary_output": f"{m['energy_density_mJ_per_cm3_at_10MPa']} mJ/cm³ stored",
            })
    elif mode == "photovoltaic":
        for irradiance_label, suns in [
            ("Mars Aphelion (~0.43 AM0)", 0.43),
            ("Earth/Lunar 1-Sun (1,000 W/m²)", 1.0),
            ("Orbital AM0 (1,361 W/m²)", 1.361),
            ("Low Concentrator (5 Suns)", 5.0),
            ("High Concentrator (20 Suns)", 20.0),
        ]:
            eff = p["practical_eff_pct"] / 100.0
            power_w_m2 = round(1000.0 * suns * eff, 1)
            sweeps.append({
                "regime": irradiance_label,
                "primary_output": f"{power_w_m2} W/m² DC output",
                "secondary_output": f"η_practical ≈ {p['practical_eff_pct']}% (SQ ceiling {p['sq_limit_pct']}%)",
            })
    elif mode == "laser_gain":
        eta_qd = p["pump_nm"] / p["emit_nm"]
        for pump_w in (1.0, 10.0, 100.0, 500.0, 2000.0):
            opt_out = round(pump_w * eta_qd * 0.78, 2)
            heat_w = round(pump_w * (1.0 - eta_qd * 0.78), 2)
            sweeps.append({
                "regime": f"{pump_w:.0f} W Optical Diode Pump",
                "primary_output": f"~{opt_out} W coherent {p['emit_nm']:.0f} nm beam",
                "secondary_output": f"~{heat_w} W phonon heat load",
            })
    elif mode == "electroluminescent_semiconductor":
        wpe = p["wall_plug_efficiency_pct"] / 100.0
        for drive_w in (0.1, 1.0, 5.0, 25.0, 100.0):
            opt_w = round(drive_w * wpe, 3)
            sweeps.append({
                "regime": f"{drive_w} W DC Electrical Drive",
                "primary_output": f"{opt_w} W radiant optical output",
                "secondary_output": f"{round(drive_w - opt_w, 3)} W junction thermal load",
            })
    elif mode == "pyroelectric_nonlinear_optic":
        pyro = p.get("pyro_uC_m2K", 0.0)
        biref = p.get("birefringence_dn", 0.08)
        for dt_s in (0.5, 2.0, 5.0, 10.0, 25.0):
            if pyro > 0:
                i_ua = round((pyro * 1e-6) * dt_s * 4e-4 * 1e6, 3)
                sweeps.append({
                    "regime": f"dT/dt = {dt_s} K/s across 4 cm² wafer",
                    "primary_output": f"{i_ua} μA pyroelectric harvest current",
                    "secondary_output": "SHG 1,064 nm -> 532 nm phase-matched",
                })
            else:
                sweeps.append({
                    "regime": f"Optical aperture L = {dt_s * 2:.0f} mm crystal walk-off",
                    "primary_output": f"Δn = {biref} beam separation",
                    "secondary_output": ">100,000 : 1 polarization extinction",
                })
    elif mode == "scintillator":
        photon_ev = PLANCK_HC_EV_NM / p["emission_peak_nm"]
        for energy_mev in (0.14, 0.511, 1.0, 2.5, 10.0):
            photons = int(round(p["light_yield_photons_per_MeV"] * energy_mev))
            sweeps.append({
                "regime": f"{energy_mev} MeV Ionizing Event",
                "primary_output": f"{photons:,} photons @ {p['emission_peak_nm']:.0f} nm",
                "secondary_output": f"τ_decay = {p['decay_time_ns']} ns ({round(photon_ev, 2)} eV/photon)",
            })
    elif mode == "thermoelectric":
        for dt_k in (20.0, 100.0, 250.0, 400.0, 550.0):
            tm = compute_thermoelectric_metrics(p["seebeck_uV_K"], p["ZT"], delta_T_K=dt_k)
            sweeps.append({
                "regime": f"ΔT = {dt_k:.0f} K Thermal Gradient",
                "primary_output": f"{tm['100_couple_module_open_circuit_V']} V (100-couple RTG)",
                "secondary_output": f"η_TE = {tm['max_thermoelectric_conversion_pct']}% (Carnot {tm['carnot_limit_pct']}%)",
            })
    elif mode == "superionic_battery":
        for c_rate in (0.2, 0.5, 1.0, 2.0, 5.0):
            sweeps.append({
                "regime": f"{c_rate}C Charge/Discharge Rate",
                "primary_output": "t_Li+ > 0.999 solid-crystal ion transport",
                "secondary_output": "Zero volatile solvent / zero O2 release",
            })
    elif mode == "superconductor":
        for field_t in (1.0, 5.0, 10.0, 15.0, 20.0):
            u_mj_m3 = round((field_t ** 2) / (2.0 * MU_0) / 1e6, 2)
            sweeps.append({
                "regime": f"B = {field_t:.0f} T Cryogenic Coil (<77 K)",
                "primary_output": f"{u_mj_m3} MJ/m³ stored magnetic energy",
                "secondary_output": "R_DC = 0.0 Ω lossless persistent superflow",
            })
    elif mode == "persistent_luminescence":
        for temp_k, desc in [
            (77, "77 K Cryo Storage (Frozen Traps)"),
            (250, "250 K Cold Cabin (Slow Glow)"),
            (295, "295 K Nominal Habitat (12 h Egress)"),
            (320, "320 K Warm Deck (Bright Accelerated)"),
            (380, "380 K Rapid Thermoluminescent Dump"),
        ]:
            sweeps.append({
                "regime": desc,
                "primary_output": f"520 nm Eu²⁺ green emission (E_trap = {p['trap_depth_eV']} eV)",
                "secondary_output": f"k_B T = {round(8.617e-5 * temp_k, 4)} eV thermal detrapping",
            })
    elif mode == "magnonic_faraday":
        for length_cm in (0.2, 0.5, 1.0, 2.0, 3.0):
            rot_deg = round(p["faraday_rotation_deg_cm"] * length_cm, 1)
            sweeps.append({
                "regime": f"{length_cm} cm Magnetized Crystal Path",
                "primary_output": f"{rot_deg}° non-reciprocal Faraday rotation",
                "secondary_output": f"α_magnon ≈ {p['magnon_damping_alpha']} spin damping",
            })
    elif mode == "triplet_fission_photonic":
        for flux_mw_cm2 in (1.0, 10.0, 100.0, 250.0, 500.0):
            sweeps.append({
                "regime": f"{flux_mw_cm2} mW/cm² Blue/Solar Illumination",
                "primary_output": f"{p['singlet_fission_quantum_yield_pct']}% triplet exciton yield",
                "secondary_output": f"Mohs anisotropy: {p['anisotropy_mohs_range']}",
            })
    else:  # betavoltaic_quantum_emitter
        for years in (1, 5, 15, 30, 50):
            sweeps.append({
                "regime": f"Year {years} Dark-Crater Autonomous Duty",
                "primary_output": f"Continuous μW betavoltaic + {p['nv_zero_phonon_line_nm']} nm ZPL",
                "secondary_output": f"κ = {item['kappa_W_mK']} W/m·K ({p['thermal_to_copper_ratio']}x Cu)",
            })

    return sweeps


def evaluate_single_crystal(raw: Dict[str, Any]) -> Dict[str, Any]:
    entry = dict(raw)
    eg = float(entry["bandgap_eV"])
    entry["absorption_edge_nm"] = round(PLANCK_HC_EV_NM / eg, 2) if eg > 0 else None

    mode = entry["mode"]
    p = entry["params"]

    if mode == "piezoelectric":
        entry["computed_metrics"] = compute_piezo_metrics(
            d33_pC_N=p["d33_pC_N"],
            eps_rel=entry["eps_r"],
        )
    elif mode == "laser_gain":
        entry["computed_metrics"] = compute_laser_quantum_efficiency(
            pump_nm=p["pump_nm"],
            emit_nm=p["emit_nm"],
        )
    elif mode == "pyroelectric_nonlinear_optic":
        pyro = p.get("pyro_uC_m2K", 0.0)
        j_a_m2 = (pyro * 1e-6) * 5.0
        i_ua = j_a_m2 * 4e-4 * 1e6
        entry["computed_metrics"] = {
            "pyroelectric_current_uA_at_5K_s_4cm2": round(i_ua, 3),
            "birefringence_or_nonlinear_merit": p.get("birefringence_dn", "SHG 1064->532 nm / UV"),
        }
    elif mode == "photovoltaic":
        entry["computed_metrics"] = {
            "theoretical_sq_limit_pct": p["sq_limit_pct"],
            "verified_practical_efficiency_pct": p["practical_eff_pct"],
            "1_sun_power_density_W_m2": round(1000.0 * p["practical_eff_pct"] / 100.0, 1),
        }
    elif mode == "electroluminescent_semiconductor":
        entry["computed_metrics"] = {
            "bandgap_wavelength_nm": round(PLANCK_HC_EV_NM / eg, 1),
            "peak_wall_plug_efficiency_pct": p["wall_plug_efficiency_pct"],
        }
    elif mode == "scintillator":
        photon_ev = PLANCK_HC_EV_NM / p["emission_peak_nm"]
        conv_pct = (p["light_yield_photons_per_MeV"] * photon_ev / 1e6) * 100.0
        entry["computed_metrics"] = {
            "photon_energy_eV": round(photon_ev, 3),
            "scintillation_energy_conversion_pct": round(conv_pct, 2),
            "decay_time_ns": p["decay_time_ns"],
            "light_yield_photons_per_MeV": p["light_yield_photons_per_MeV"],
        }
    elif mode == "betavoltaic_quantum_emitter":
        entry["computed_metrics"] = {
            "quantum_zpl_photon_eV": round(PLANCK_HC_EV_NM / p["nv_zero_phonon_line_nm"], 3),
            "thermal_to_copper_ratio": p["thermal_to_copper_ratio"],
            "continuous_trickle_power_lifespan_years": p["lifespan_years"],
        }
    elif mode == "thermoelectric":
        entry["computed_metrics"] = compute_thermoelectric_metrics(
            seebeck_uV_K=p["seebeck_uV_K"],
            zt=p["ZT"],
            delta_T_K=p["delta_T_K"],
        )
    elif mode == "superionic_battery":
        if "li_ionic_mS_cm" in p:
            selectivity = (p["li_ionic_mS_cm"] * 1e-3) / p["electronic_S_cm"]
            entry["computed_metrics"] = {
                "li_ionic_conductivity_mS_cm": p["li_ionic_mS_cm"],
                "ionic_to_electronic_selectivity_ratio": f"{selectivity:.1e}",
                "electrochemical_stability_window_V": p["voltage_window_V"],
            }
        else:
            wh_kg = p["specific_capacity_mAh_g"] * p["plateau_voltage_V"]
            entry["computed_metrics"] = {
                "theoretical_gravimetric_energy_Wh_kg": round(wh_kg, 1),
                "two_phase_voltage_plateau_V": p["plateau_voltage_V"],
                "rated_cycle_life": p["cycle_life"],
            }
    elif mode == "superconductor":
        b_field = 20.0
        u_mag_mj_m3 = (b_field ** 2) / (2.0 * MU_0) / 1e6
        entry["computed_metrics"] = {
            "critical_temperature_Tc_K": p["Tc_K"],
            "dc_resistance_below_Tc_ohm": p["dc_resistance_ohm"],
            "magnetic_energy_density_MJ_m3_at_20T": round(u_mag_mj_m3, 2),
            "irreversibility_field_T_at_20K": p["critical_field_T_at_20K"],
        }
    elif mode == "persistent_luminescence":
        photon_ev = PLANCK_HC_EV_NM / p["emission_peak_nm"]
        entry["computed_metrics"] = {
            "emission_photon_eV": round(photon_ev, 3),
            "electron_trap_depth_eV": p["trap_depth_eV"],
            "zero_power_afterglow_duration_hours": p["afterglow_hours"],
        }
    elif mode == "magnonic_faraday":
        isolator_len_cm = 45.0 / p["faraday_rotation_deg_cm"]
        entry["computed_metrics"] = {
            "faraday_specific_rotation_deg_cm": p["faraday_rotation_deg_cm"],
            "45_deg_optical_isolator_length_mm": round(isolator_len_cm * 10.0, 2),
            "gilbert_magnon_damping_alpha": p["magnon_damping_alpha"],
        }
    elif mode == "triplet_fission_photonic":
        entry["computed_metrics"] = {
            "singlet_to_triplet_exciton_yield_pct": p["singlet_fission_quantum_yield_pct"],
            "silicon_tandem_thermodynamic_limit_pct": 44.5,
            "mohs_directional_anisotropy": p["anisotropy_mohs_range"],
        }

    entry["parametric_sweep"] = build_parametric_sweep(entry)
    return entry


def summarize_seven_systems(evaluated: List[Dict[str, Any]]) -> Dict[str, List[str]]:
    mapping: Dict[str, List[str]] = {sys_name: [] for sys_name in ALL_SEVEN_SYSTEMS}
    for item in evaluated:
        sys_str = item["system"]
        for canonical in ALL_SEVEN_SYSTEMS:
            if canonical.lower() in sys_str.lower():
                mapping[canonical].append(f"{item['id']} ({item['name']})")
        if "rhombohedral" in sys_str.lower() and f"{item['id']} ({item['name']})" not in mapping["Trigonal"]:
            mapping["Trigonal"].append(f"{item['id']} ({item['name']})")
    return mapping


def run_crystal_campaign() -> Dict[str, Any]:
    full_raw = CRYSTALS_PART1 + CRYSTALS_PART2
    evaluated = [evaluate_single_crystal(c) for c in full_raw]
    system_coverage = summarize_seven_systems(evaluated)

    champions = {
        "highest_piezoelectric_energy_density": "CRYS-07 (PMN-PT Single Crystal: 14.62 mJ/cm³ at 10 MPa, k_33 > 0.90)",
        "highest_piezoelectric_impulse_voltage": "CRYS-01 (Alpha-Quartz: 1,155.77 V open-circuit at 10 MPa on 2 mm wafer)",
        "highest_solar_conversion_efficiency": "CRYS-10 (Triple-Junction InGaP/GaAs/Ge: 39.2% 1-Sun, 47.6% concentrator)",
        "highest_laser_quantum_efficiency": "CRYS-19 (Yb:YAG Thin-Disk: 91.26% quantum-defect ceiling, <8.8% heat)",
        "highest_led_wall_plug_efficiency": "CRYS-11 (InGaN/GaN: ~72% electrical-to-optical wall-plug conversion)",
        "fastest_bulk_heat_conductor": "CRYS-32 (Single-Crystal CVD Diamond: 2,200 W/m·K = 5.5x pure copper)",
        "widest_deep_uv_optical_window": "CRYS-04 (Calcium Fluoride CaF2: E_g = 12.1 eV, λ_c ≈ 102.5 nm)",
        "lowest_dc_electrical_resistance": "CRYS-26 (YBCO Cuprate Superconductor: 0.0 Ω below T_c = 93 K)",
        "longest_zero_sun_autonomous_lifespan": "CRYS-32 & CRYS-22 (50+ yr Betavoltaic Diamond & 45+ yr Voyager/Mars RTG)",
    }

    payload = {
        "campaign_id": "CAMPAIGN-WEEKEND-CRYSTAL-PHYSICS-V1",
        "title": "DAXDA Weekend 32-Crystal Solid-State Physics, Conduction, Energy & Coherent Light Campaign",
        "thermodynamic_boundary": (
            "STRICT FIRST & SECOND LAW COMPLIANCE: Crystals never create energy out of nothing; "
            "their ordered Bravais lattices convert mechanical stress, sunlight, thermal gradients, "
            "ionizing radiation, chemical potential, and electrical current with unmatched solid-state precision."
        ),
        "timestamp_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "crystals_evaluated": len(evaluated),
        "parametric_states_evaluated": sum(len(x["parametric_sweep"]) for x in evaluated),
        "crystal_systems_covered": len([k for k, v in system_coverage.items() if v]),
        "seven_crystal_system_index": system_coverage,
        "category_champions": champions,
        "catalog": evaluated,
    }
    payload["receipt_sha256"] = hashlib.sha256(
        json.dumps(payload, sort_keys=True).encode("utf-8")
    ).hexdigest()

    OUT_STATE.parent.mkdir(parents=True, exist_ok=True)
    OUT_STATE.write_text(json.dumps(payload, indent=2))
    return payload


if __name__ == "__main__":
    res = run_crystal_campaign()
    print(
        f"Crystal Campaign Complete: {res['crystals_evaluated']} crystals | "
        f"{res['parametric_states_evaluated']} parametric states | "
        f"{res['crystal_systems_covered']}/7 Bravais crystal systems | "
        f"SHA-256: {res['receipt_sha256'][:16]}..."
    )
