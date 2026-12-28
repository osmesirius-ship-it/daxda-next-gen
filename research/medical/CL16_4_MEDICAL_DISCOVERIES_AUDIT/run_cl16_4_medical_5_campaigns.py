#!/usr/bin/env python3
# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA Cl(16,4) Five-Domain Medical Discoveries Feasibility Audit
================================================================
Runs five deterministic Cl(16,4) feasibility & physics audits across the five
primary biomedical/medical discovery streams in the DAXDA workspace:

  1. DAXDA-EMO : Electromagnetic Waveform & Bioelectric Oncology
  2. DAXDA-MSR : Multiple Sclerosis Remyelination Trifecta (MS-REF-GEN-0231)
  3. DAXDA-CRC : Cellular Regeneration Chamber (670/810 nm PBM + Bioelectric + SQUID)
  4. DAXDA-SEN : Open-System Biological Senescence & Partial Reprogramming
  5. DAXDA-BCI : Cognitive Neuroscience, Neuro-fMRI Decoding & Clinical Support

Uses DAXDA's SparseMultivectorCl16_4 (2^20 blades, signature (+1)^16 (-1)^4),
HyperValidator C(16,4) = 1,820 configuration space, and NicoleProtocolGate.

EPISTEMIC STATUS
----------------
* Evidence scores (16 positive axes) and obstruction scores (4 negative axes)
  are HUMAN-ASSIGNED literature ratings with explicit rationale in each entry.
* The Cl(16,4) quadratic norm Q is a deterministic ranking of those inputs.
  It does NOT generate new biological or clinical evidence.
* Confirmed vs. hypothesis status comes from the documented evidence_level
  field, never from Q.
* Not medical advice; not a clinical treatment protocol.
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

from cl16_4_sparse_engine import SparseMultivectorCl16_4  # noqa: E402
from daxda_engine.cl16_4.integration.daxda_engine import ENGINE_INTEGRATION  # noqa: E402

try:
    from daxda_guard.nicole_gate import NicoleProtocolGate  # noqa: E402
    GATE_AVAILABLE = True
    GATE_IMPORT_ERROR = ""
except Exception as _gate_err:
    NicoleProtocolGate = None  # type: ignore
    GATE_AVAILABLE = False
    GATE_IMPORT_ERROR = f"{type(_gate_err).__name__}: {_gate_err}"

# ---------------------------------------------------------------------------
# Shared Cl(16,4) basis (same 16+4 structure as DAXDA-PLO for cross-audit comparison)
# ---------------------------------------------------------------------------
POSITIVE_AXES_16 = [
    "e1:Physical_Or_Biological_Mechanism_Established",
    "e2:Delivery_Or_Penetration_Feasible",
    "e3:Dose_Or_Power_Window_Sufficient",
    "e4:Spatial_Or_Target_Precision",
    "e5:Selectivity_Over_Healthy_Tissue",
    "e6:In_Vitro_Evidence",
    "e7:In_Vivo_Animal_Evidence",
    "e8:Human_Clinical_Evidence",
    "e9:Regulatory_Clearance",
    "e10:Independent_Replication",
    "e11:Real_Time_Monitoring_Or_Biomarker",
    "e12:Safety_Profile_Characterized",
    "e13:Engineering_Or_CMC_Maturity",
    "e14:Physics_And_Thermodynamics_Consistency",
    "e15:Systemic_Or_Real_World_Applicability",
    "e16:Peer_Reviewed_Publication",
]

NEGATIVE_OBSTRUCTION_AXES_4 = [
    "e17:Physical_Penetration_Or_Biophysical_Barrier",
    "e18:Delivery_Power_Or_CMC_Gap",
    "e19:Absence_Of_Experimental_Data",
    "e20:Physics_Biology_Or_Evidentiary_Contradiction",
]


# ---------------------------------------------------------------------------
# First-principles calculations for each of the 5 domains
# ---------------------------------------------------------------------------
def physics_em_oncology() -> Dict[str, Any]:
    """Electromagnetic skin depth in soft tissue, RC membrane damping, and SAR."""
    mu0 = 4.0 * math.pi * 1e-7
    eps0 = 8.8541878128e-12
    # Approximate muscle/soft-tissue dielectric parameters (Gabriel 1996 order-of-magnitude)
    bands = [
        (1.0e5, 0.36, 8000.0, "100 kHz (TTFields lower band)"),
        (2.0e5, 0.38, 6000.0, "200 kHz (TTFields GBM clinical frequency)"),
        (1.356e7, 0.63, 138.0, "13.56 MHz (ISM RF hyperthermia)"),
        (9.15e8, 0.95, 55.0, "915 MHz (Microwave ablation)"),
        (2.45e9, 1.74, 52.7, "2.45 GHz (Microwave ablation)"),
        (1.0e10, 10.6, 42.8, "10 GHz (X-band)"),
    ]
    skin_rows = []
    for f, sigma, eps_r, label in bands:
        omega = 2.0 * math.pi * f
        eps = eps0 * eps_r
        # Exact lossy-medium attenuation constant alpha (Np/m)
        alpha = omega * math.sqrt((mu0 * eps / 2.0) * (math.sqrt(1.0 + (sigma / (omega * eps)) ** 2) - 1.0))
        skin_m = 1.0 / alpha  # 1/e field depth
        power_depth_m = 1.0 / (2.0 * alpha)  # 1/e power depth
        skin_rows.append({
            "label": label,
            "frequency_hz": f,
            "conductivity_S_m": sigma,
            "rel_permittivity": eps_r,
            "field_skin_depth_cm": round(skin_m * 100.0, 2),
            "power_1e_depth_cm": round(power_depth_m * 100.0, 2),
        })

    # Cell membrane RC vs LC check:
    # Typical membrane capacitance C_m ~ 1 uF/cm^2 = 0.01 F/m^2; specific resistance R_m ~ 0.1-1 ohm*m^2
    # Cell diameter d ~ 15 um -> R_cell ~ 1e8 ohm, C_cell ~ 7e-12 F -> tau = RC ~ 0.7 ms
    # Geometric inductance of a 15 um loop: L ~ mu0 * d ~ 1.9e-11 H
    c_cell = 7.0e-12
    r_cell = 1.0e8
    l_cell = mu0 * 15e-6
    q_factor = (1.0 / r_cell) * math.sqrt(l_cell / c_cell)
    return {
        "skin_depth_vs_frequency": skin_rows,
        "membrane_resonator_check": {
            "C_cell_F": c_cell,
            "R_cell_ohm": r_cell,
            "L_geom_H": float(f"{l_cell:.3e}"),
            "quality_factor_Q": float(f"{q_factor:.3e}"),
            "interpretation": (
                "Q << 1 (order 10^-8): a biological cell membrane in conductive saline is heavily "
                "overdamped (an RC low-pass filter, not a high-Q LC tank). It has no sharp "
                "f_res = 1/(2*pi*sqrt(L_m C_m)) resonance peak that a 180 deg phase-conjugate wave can cancel."
            ),
        },
        "key_finding": (
            "EM fields at 100-300 kHz penetrate human tissue cleanly (field skin depth > 1 m) and "
            "clinically disrupt mitosis (TTFields). However, the Grand Suite's '180 deg phase-conjugate "
            "destructive interference at f_res = 1/(2*pi*sqrt(L_m C_m))' fails first-principles circuit "
            "physics because cell membranes are overdamped (Q ~ 10^-8) and cellular oscillations are incoherent."
        ),
    }


def physics_ms_remyelination() -> Dict[str, Any]:
    """Receptor occupancy (Hill-Langmuir) and myelinated CNS conduction velocity bounds."""
    ki_nm = 13.13  # Claimed MS-REF-GEN-0231 GPR17 Ki
    occ_rows = []
    for c_free_nm in (1.0, 13.13, 50.0, 189.0, 500.0):
        occ = c_free_nm / (c_free_nm + ki_nm)
        occ_rows.append({
            "unbound_brain_conc_nM": c_free_nm,
            "gpr17_occupancy_pct": round(occ * 100.0, 2),
        })
    # Hursh / Rushton scaling: v (m/s) ~ 6 * D_outer (um) for myelinated axons
    axon_rows = [
        {"tract": "Human optic nerve / CNS small myelinated (D ~ 1-2 um)", "typical_velocity_m_s": "6-12"},
        {"tract": "Human corticospinal tract (D ~ 3-10 um)", "typical_velocity_m_s": "18-60"},
        {"tract": "Peripheral A-alpha motor fiber (D ~ 15-20 um)", "typical_velocity_m_s": "90-120"},
    ]
    return {
        "hill_langmuir_occupancy_at_Ki_13_13nM": occ_rows,
        "conduction_velocity_physiology": axon_rows,
        "key_finding": (
            "Achieving 93.5% occupancy at Ki = 13.13 nM requires ~189 nM unbound brain concentration "
            "at trough — a nontrivial CNS pharmacokinetics bar that cannot be verified without a defined "
            "chemical structure (SMILES). Furthermore, 120 m/s is the peripheral A-alpha fiber ceiling, "
            "not a CNS optic/corticospinal tract velocity."
        ),
    }


def physics_cellular_regen() -> Dict[str, Any]:
    """Optical diffusion penetration depth at 670/810 nm and SQUID vs RF incompatibility."""
    # Diffusion approximation: mu_eff = sqrt(3 * mu_a * (mu_a + mu_s'))
    # Representative soft tissue (skin/muscle) values in mm^-1 (Jacques 2013 order-of-magnitude)
    optical_rows = []
    for wl_nm, mu_a, mu_sp, note in [
        (670, 0.04, 1.5, "Red PBM (cytochrome c oxidase band)"),
        (810, 0.015, 1.0, "NIR optical window (deeper tissue penetration)"),
        (1064, 0.02, 0.8, "NIR-II"),
    ]:
        mu_eff = math.sqrt(3.0 * mu_a * (mu_a + mu_sp))
        delta_mm = 1.0 / mu_eff
        atten_2cm = math.exp(-mu_eff * 20.0)
        optical_rows.append({
            "wavelength_nm": wl_nm,
            "note": note,
            "mu_eff_per_mm": round(mu_eff, 4),
            "penetration_1e_mm": round(delta_mm, 2),
            "fraction_remaining_at_2cm": float(f"{atten_2cm:.3e}"),
        })
    return {
        "optical_penetration": optical_rows,
        "squid_vs_rf_compatibility": {
            "typical_brain_heart_field_T": "1e-13 to 1e-10 T (fT to pT)",
            "active_therapeutic_rf_field_T": "1e-6 to 1e-3 T (uT to mT)",
            "dynamic_range_clash_orders_of_magnitude": "6 to 10 orders of magnitude",
            "interpretation": (
                "Superconducting SQUIDs require magnetically shielded rooms and saturate or lose "
                "flux lock under active RF transmission; simultaneous read-write in one chamber "
                "requires strict time-division gating and shielding, not continuous co-operation."
            ),
        },
        "key_finding": (
            "670 nm light has a ~2.3 mm 1/e penetration depth (only ~0.02% reaches 2 cm depth), so "
            "external 670 nm LEDs/diodes reach superficial tissues, not deep organs. Claimed >400% ATP "
            "surge and '>200% V_mem reversal in 60 min' are unmeasured and physiologically ill-posed."
        ),
    }


def physics_senescence() -> Dict[str, Any]:
    """Prigogine open-system entropy export and Gompertz-Makeham mortality dynamics."""
    p_basal_w = 90.0  # W basal metabolic rate
    t_body_k = 310.15  # 37 C
    s_export_w_k = p_basal_w / t_body_k
    alpha = 0.085  # yr^-1 human Gompertz slope
    doubling_yr = math.log(2.0) / alpha
    # Extrinsic accident hazard h_acc ~ 5e-4 / yr -> median lifespan if alpha = 0
    h_acc = 5.0e-4
    median_negligible_senescence_yr = math.log(2.0) / h_acc
    return {
        "prigogine_entropy_export": {
            "basal_metabolic_power_W": p_basal_w,
            "body_temperature_K": t_body_k,
            "min_entropy_export_W_per_K": round(s_export_w_k, 4),
            "second_law_verdict": "dS_systemic/dt > 0 is mandatory; zero-entropy-increase immortality is impossible.",
        },
        "gompertz_makeham": {
            "human_alpha_per_yr": alpha,
            "mortality_rate_doubling_time_yr": round(doubling_yr, 2),
            "extrinsic_hazard_per_yr": h_acc,
            "median_lifespan_if_alpha_zero_yr": round(median_negligible_senescence_yr, 0),
        },
        "key_finding": (
            "Maintaining low biological entropy is physically allowed only as an open dissipative "
            "system exporting >= 0.29 W/K to the environment. Real longevity levers (senolytics, "
            "mTOR modulation, cyclic partial reprogramming) have measurable biomarkers but remain "
            "preclinical or early-phase in humans."
        ),
    }


def physics_neuro_bci() -> Dict[str, Any]:
    """Neuro-recording latency, spatial resolution, and channel-rate comparison."""
    modalities = [
        {"modality": "Intracortical microelectrode (Utah array)", "spatial_res_mm": 0.1, "temporal_res_ms": 1.0, "invasiveness": "High (craniotomy)", "human_status": "Clinical trials"},
        {"modality": "ECoG (subdural/epidural grid)", "spatial_res_mm": 2.0, "temporal_res_ms": 5.0, "invasiveness": "Moderate (surgical)", "human_status": "Clinical / trials"},
        {"modality": "Scalp EEG", "spatial_res_mm": 30.0, "temporal_res_ms": 5.0, "invasiveness": "Non-invasive", "human_status": "Clinical standard (diagnostics)"},
        {"modality": "Task/semantic fMRI (BOLD)", "spatial_res_mm": 2.0, "temporal_res_ms": 4000.0, "invasiveness": "Non-invasive (scanner)", "human_status": "Research / clinical mapping"},
    ]
    return {
        "modality_bounds": modalities,
        "key_finding": (
            "fMRI BOLD latency (~4-6 s) is ~4,000x slower than neural spikes (~1 ms), and skull "
            "attenuation smears scalp EEG to ~2-4 cm. Software benchmarks (e.g. neuro_fmri_benchmark "
            "running CKA/Procrustes in 134 ms on 500 synthetic stimuli) measure compute speed, not "
            "clinical decoding accuracy. Mental health screening tools must remain clinician-in-the-loop."
        ),
    }


# ---------------------------------------------------------------------------
# Campaign definitions (5 domains)
# ---------------------------------------------------------------------------
def build_campaigns() -> List[Dict[str, Any]]:
    return [
        {
            "code": "DAXDA-EMO",
            "slug": "em_oncology",
            "title": "Electromagnetic Waveform & Bioelectric Oncology Feasibility Audit",
            "report_filename": "DAXDA_EMO_EM_ONCOLOGY_REPORT.md",
            "json_filename": "cl16_4_em_oncology_report.json",
            "source_workspace_file": "docs/grand_challenge_suites/daxda_grand_suite_oncology_cancer_eradication.md",
            "physics_fn": physics_em_oncology,
            "verdict": (
                "Intermediate-frequency electric fields (TTFields, 100-300 kHz) and thermal/electroporation "
                "EM modalities (IRE, RFA/MWA) are real, clinically established cancer treatments. "
                "The Grand Suite's '180 deg phase-conjugate EM waveform at f_res = 1/(2*pi*sqrt(L_m C_m))' "
                "is physically obstructed: cell membranes are heavily overdamped RC filters (Q ~ 10^-8) "
                "with no sharp LC resonance, and its stated pH 6.5->7.2 falsifier has never been measured."
            ),
            "literature_to_verify": [
                "Stupp et al., 'Effect of Tumor-Treating Fields Plus Maintenance Temozolomide vs Maintenance Temozolomide Alone on Survival in Patients With Glioblastoma', JAMA 318(23), 2306-2316 (2017).",
                "FDA approvals/clearances for Optune (TTFields) in glioblastoma, mesothelioma, and metastatic NSCLC.",
                "Davalos, Mir & Rubinsky, 'Tissue ablation with irreversible electroporation', Ann. Biomed. Eng. 33, 223-231 (2005).",
                "Gabriel, Lau & Gabriel, 'The dielectric properties of biological tissues', Phys. Med. Biol. 41, 2251-2293 (1996).",
                "Levin, 'Bioelectric signaling: Reprogrammable circuits underlying embryogenesis, regeneration, and cancer', Cell 184(8), 1971-1989 (2021).",
            ],
            "hypotheses": [
                {
                    "hypothesis_id": "EMO-01",
                    "name": "Tumor Treating Fields (TTFields, 100-300 kHz alternating electric fields) disrupt mitosis",
                    "evidence_level": "CONFIRMED - Phase 3 RCTs and FDA approvals (GBM, mesothelioma, NSCLC)",
                    "rationale": "Low-intensity (1-3 V/cm) 200 kHz alternating fields penetrate tissue cleanly and extend survival in randomized trials when combined with standard therapy; local/regional, not standalone cure.",
                    "is_control": False,
                    "vec16": [0.92, 0.94, 0.92, 0.80, 0.72, 0.95, 0.95, 0.93, 0.95, 0.90, 0.75, 0.90, 0.95, 0.98, 0.35, 0.96],
                    "obs4": [0.05, 0.00, 0.00, 0.00],
                },
                {
                    "hypothesis_id": "EMO-02",
                    "name": "Irreversible Electroporation (IRE / NanoKnife) non-thermal membrane ablation",
                    "evidence_level": "CONFIRMED - FDA 510(k) cleared for soft-tissue ablation",
                    "rationale": "High-voltage microsecond DC pulses create permanent nanopores in cell membranes while sparing extracellular matrix; requires needle placement under imaging.",
                    "is_control": False,
                    "vec16": [0.95, 0.90, 0.95, 0.90, 0.55, 0.95, 0.95, 0.85, 0.88, 0.90, 0.82, 0.82, 0.92, 0.99, 0.20, 0.94],
                    "obs4": [0.05, 0.00, 0.00, 0.00],
                },
                {
                    "hypothesis_id": "EMO-03",
                    "name": "RF / Microwave thermal ablation (RFA / MWA) of solid tumours",
                    "evidence_level": "CONFIRMED - standard clinical interventional oncology modality",
                    "rationale": "450 kHz-2.45 GHz needle applicators heat focal lesions past necrosis threshold; routine clinical standard for liver, lung, kidney lesions.",
                    "is_control": False,
                    "vec16": [0.98, 0.92, 0.98, 0.88, 0.45, 0.95, 0.95, 0.95, 0.96, 0.96, 0.88, 0.88, 0.97, 0.99, 0.20, 0.97],
                    "obs4": [0.05, 0.00, 0.00, 0.00],
                },
                {
                    "hypothesis_id": "EMO-04",
                    "name": "Modulated RF hyperthermia (13.56 MHz / phased RF) as radiation/chemo sensitizer",
                    "evidence_level": "HYPOTHESIS (clinical evidence in subsets) - active trials, regional use",
                    "rationale": "Mild hyperthermia (40-43 C) improves tumour oxygenation and radiosensitization; non-thermal selective mechanisms remain debated.",
                    "is_control": False,
                    "vec16": [0.80, 0.85, 0.85, 0.72, 0.55, 0.85, 0.82, 0.68, 0.50, 0.70, 0.75, 0.78, 0.80, 0.95, 0.25, 0.85],
                    "obs4": [0.10, 0.05, 0.15, 0.05],
                },
                {
                    "hypothesis_id": "EMO-05",
                    "name": "Pharmacological ion-channel hyperpolarization of tumour V_mem (bioelectric reprogramming)",
                    "evidence_level": "HYPOTHESIS - preclinical animal/in vitro evidence (Levin lab & others), no human trials",
                    "rationale": "Altering resting membrane potential via ion-channel drugs can suppress oncogene-induced tumour-like growths in frogs/models; human translation unproven.",
                    "is_control": False,
                    "vec16": [0.70, 0.75, 0.65, 0.50, 0.55, 0.78, 0.65, 0.05, 0.00, 0.45, 0.55, 0.35, 0.45, 0.90, 0.45, 0.78],
                    "obs4": [0.15, 0.25, 0.50, 0.05],
                },
                {
                    "hypothesis_id": "EMO-06",
                    "name": "Tuned pulsed EM fields (PEMF) selectively shifting tumour extracellular pH",
                    "evidence_level": "HYPOTHESIS - speculative preclinical; no reproducible clinical effect",
                    "rationale": "Weak PEMF effects on ion flux are reported in some cell studies, but reproducible pH normalization from 6.5 to 7.2 in 4 h has not been demonstrated.",
                    "is_control": False,
                    "vec16": [0.35, 0.80, 0.45, 0.40, 0.35, 0.35, 0.15, 0.05, 0.00, 0.15, 0.40, 0.60, 0.50, 0.70, 0.20, 0.40],
                    "obs4": [0.30, 0.40, 0.75, 0.35],
                },
                {
                    "hypothesis_id": "EMO-C1",
                    "name": "180 deg phase-conjugate EM waveform at f_res = 1/(2*pi*sqrt(L_m C_m)) cancels tumour bioelectric boundary",
                    "evidence_level": "REJECTED - cell membranes are overdamped RC filters (Q ~ 10^-8), not LC resonators",
                    "rationale": "Membrane inductance is negligible (~10^-11 H) vs resistance (~10^8 ohm), yielding Q ~ 10^-8. No sharp resonant frequency exists to phase-conjugate, and neighbouring cells are not phase-locked.",
                    "is_control": True,
                    "vec16": [0.05, 0.40, 0.10, 0.05, 0.05, 0.00, 0.00, 0.00, 0.00, 0.00, 0.05, 0.05, 0.05, 0.05, 0.00, 0.00],
                    "obs4": [0.95, 0.90, 1.00, 1.00],
                },
                {
                    "hypothesis_id": "EMO-C2",
                    "name": "Hybrid EM + THz phonon laser simultaneously eradicates solid and metastatic cancer",
                    "evidence_level": "REJECTED - THz phonon penetration < 1 nm; local fields do not clear disseminated metastases",
                    "rationale": "Combining an unverified EM phase-conjugate concept with a THz phonon source does not overcome sub-nanometre acoustic attenuation or metastatic spread.",
                    "is_control": True,
                    "vec16": [0.05, 0.00, 0.00, 0.05, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.05, 0.00, 0.00],
                    "obs4": [1.00, 1.00, 1.00, 1.00],
                },
                {
                    "hypothesis_id": "EMO-C3",
                    "name": "DAXDA V11.1 Grand Suite oncology document is an empirical test result",
                    "evidence_level": "REJECTED AS EVIDENCE - procedurally generated text, zero measurements",
                    "rationale": "Generated by grand_challenge_orchestrator.py with repeated paragraphs; its pH 6.5->7.2 falsifier has never been tested in any lab.",
                    "is_control": True,
                    "vec16": [0.05, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.10, 0.00, 0.00],
                    "obs4": [1.00, 1.00, 1.00, 1.00],
                },
            ],
        },
        {
            "code": "DAXDA-MSR",
            "slug": "ms_remyelination",
            "title": "Multiple Sclerosis Remyelination Trifecta Feasibility Audit",
            "report_filename": "DAXDA_MSR_MS_REMYELINATION_REPORT.md",
            "json_filename": "cl16_4_ms_remyelination_report.json",
            "source_workspace_file": "MS_CLINICAL_CAMPAIGN/03_CAMPAIGN_REPORTS_AND_NOTES/MS_SCIENTIFIC_DISCOVERY_CAMPAIGN_REPORT.md",
            "physics_fn": physics_ms_remyelination,
            "verdict": (
                "The biological rationale (targeting OPC differentiation, bioenergetics, and EBV) is "
                "grounded in real literature, and clemastine / CNM-Au8 have Phase 2 human data. "
                "However, candidate MS-REF-GEN-0231 has NO defined chemical structure (SMILES), "
                "NO laboratory assay data, and ceiling-pinned simulation scores (120 m/s, 99.49%, 99.8%). "
                "It is a T1 computational hypothesis only; Investigator Brochure assay tables and FDA "
                "Breakthrough filing language are unsupported and must not be submitted."
            ),
            "literature_to_verify": [
                "Bjornevik et al., 'Longitudinal analysis reveals high prevalence of Epstein-Barr virus associated with multiple sclerosis', Science 375, 296-301 (2022).",
                "Green et al., 'Clemastine fumarate as a remyelinating therapy for multiple sclerosis (ReBUILD): a randomised, controlled, double-blind, crossover trial', Lancet 390, 2481-2489 (2017).",
                "Chen et al., 'GPR17 is a negative regulator of oligodendrocyte differentiation', Nature Neuroscience (2009) / Fumagalli et al., Front. Cell. Neurosci. (2019).",
                "Clene Nanomedicine REPAIR-MS (NCT03993171) Phase 2 31P-MRS brain bioenergetics study of CNM-Au8.",
            ],
            "hypotheses": [
                {
                    "hypothesis_id": "MSR-01",
                    "name": "Clemastine fumarate (muscarinic antagonist) accelerates VEP P100 latency in chronic optic neuropathy",
                    "evidence_level": "CONFIRMED (Phase 2 proof-of-concept) - ReBUILD RCT (Lancet 2017); not FDA-approved for MS",
                    "rationale": "Modest, statistically significant VEP latency reduction (~1.7 ms/eye) in a randomized crossover trial; demonstrates pharmacological remyelination is measurable in humans.",
                    "is_control": False,
                    "vec16": [0.88, 0.88, 0.82, 0.78, 0.72, 0.92, 0.90, 0.85, 0.35, 0.82, 0.88, 0.85, 0.95, 0.98, 0.82, 0.96],
                    "obs4": [0.05, 0.05, 0.05, 0.00],
                },
                {
                    "hypothesis_id": "MSR-02",
                    "name": "Nanocatalytic gold suspension (CNM-Au8) improves brain NAD+/NADH bioenergetics in MS",
                    "evidence_level": "HYPOTHESIS (Phase 2 biomarker data) - REPAIR-MS 31P-MRS signal; Phase 3 clinical efficacy pending",
                    "rationale": "Phase 2 imaging showed NAD+/NADH ratio shifts; clinical disability reversal not yet proven in pivotal Phase 3.",
                    "is_control": False,
                    "vec16": [0.75, 0.80, 0.80, 0.70, 0.75, 0.85, 0.82, 0.65, 0.15, 0.60, 0.82, 0.82, 0.85, 0.92, 0.75, 0.80],
                    "obs4": [0.10, 0.10, 0.25, 0.00],
                },
                {
                    "hypothesis_id": "MSR-03",
                    "name": "Small-molecule GPR17 antagonism (published tool compounds) promotes OPC maturation in vitro / in vivo",
                    "evidence_level": "HYPOTHESIS - strong preclinical literature, no approved human MS drug yet",
                    "rationale": "Genetic and pharmacological GPR17 inhibition accelerates OPC maturation in rodent demyelination models; human CNS PK/efficacy remains to be proven.",
                    "is_control": False,
                    "vec16": [0.85, 0.70, 0.70, 0.80, 0.75, 0.88, 0.80, 0.10, 0.05, 0.75, 0.70, 0.55, 0.65, 0.95, 0.70, 0.88],
                    "obs4": [0.15, 0.20, 0.45, 0.00],
                },
                {
                    "hypothesis_id": "MSR-04",
                    "name": "EBV-directed antiviral or T-cell therapy slows MS progression",
                    "evidence_level": "HYPOTHESIS - strong epidemiological link (Science 2022), early trials mixed (ATA188 missed Phase 2 primary)",
                    "rationale": "EBV is a near-necessary trigger for MS, but whether post-onset EBV suppression reverses established disability is still under clinical investigation.",
                    "is_control": False,
                    "vec16": [0.82, 0.72, 0.68, 0.72, 0.75, 0.75, 0.60, 0.40, 0.05, 0.55, 0.68, 0.70, 0.72, 0.95, 0.80, 0.90],
                    "obs4": [0.15, 0.15, 0.40, 0.05],
                },
                {
                    "hypothesis_id": "MSR-05",
                    "name": "Combination GPR17 antagonist + bioenergetic support + EBV suppression tested in OPC/animal models",
                    "evidence_level": "HYPOTHESIS - untested multi-target combination concept",
                    "rationale": "Mechanistically plausible to test sequentially in vitro with defined reference compounds, but drug-drug interactions and dosing windows are unknown.",
                    "is_control": False,
                    "vec16": [0.70, 0.55, 0.50, 0.65, 0.60, 0.25, 0.10, 0.00, 0.00, 0.10, 0.65, 0.25, 0.30, 0.90, 0.60, 0.35],
                    "obs4": [0.25, 0.50, 0.80, 0.05],
                },
                {
                    "hypothesis_id": "MSR-C1",
                    "name": "MS-REF-GEN-0231 achieves 120 m/s CNS velocity, 99.49% OPC yield, and 99.8% suppression",
                    "evidence_level": "REJECTED AS EVIDENCE - ceiling-pinned optimiser output with no chemical structure (SMILES)",
                    "rationale": "No molecule has been defined or synthesized; 120 m/s is a peripheral A-alpha fiber ceiling, and near-100% yields are simulation artefacts.",
                    "is_control": True,
                    "vec16": [0.15, 0.05, 0.05, 0.10, 0.05, 0.00, 0.00, 0.00, 0.00, 0.00, 0.05, 0.00, 0.00, 0.15, 0.00, 0.00],
                    "obs4": [0.90, 1.00, 1.00, 0.95],
                },
                {
                    "hypothesis_id": "MSR-C2",
                    "name": "Investigator Brochure CYP/chromosomal assays and Oct 2026 FDA Breakthrough filing are real records",
                    "evidence_level": "REJECTED AS EVIDENCE - unsupported text without raw lab data or IND/FDA correspondence",
                    "rationale": "Assay results cannot exist for an unsynthesized compound; Breakthrough Therapy requires an active IND and preliminary clinical data.",
                    "is_control": True,
                    "vec16": [0.05, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.05, 0.00, 0.00],
                    "obs4": [1.00, 1.00, 1.00, 1.00],
                },
            ],
        },
        {
            "code": "DAXDA-CRC",
            "slug": "cellular_regen",
            "title": "Cellular Regeneration Chamber (PBM + Bioelectric + SQUID) Feasibility Audit",
            "report_filename": "DAXDA_CRC_CELLULAR_REGEN_REPORT.md",
            "json_filename": "cl16_4_cellular_regen_report.json",
            "source_workspace_file": "docs/grand_challenge_suites/daxda_cellular_regeneration_chamber.md",
            "physics_fn": physics_cellular_regen,
            "verdict": (
                "Superficial 670/810 nm photobiomodulation (e.g., oral mucositis, wound care) and "
                "hyperbaric oxygen (specific indications) are real clinical tools, and SQUIDs are "
                "established passive magnetometers. The 'Elysium Bed' combining simultaneous SQUID "
                "mapping + active phase-conjugate RF + 670 nm LEDs to drive >400% ATP and >200% V_mem "
                "reversal in 60 min is physically obstructed (670 nm penetration ~2.3 mm; active RF "
                "quenches/saturates SQUIDs; zero experimental data)."
            ),
            "literature_to_verify": [
                "Zadik et al., MASCC/ISOO clinical practice guidelines for photobiomodulation in cancer-therapy oral mucositis, Support. Care Cancer 27, 3969-3983 (2019).",
                "Jacques, 'Optical properties of biological tissues: a review', Phys. Med. Biol. 58, R37-R61 (2013).",
                "Hamblin, 'Mechanisms and mitochondrial redox signaling in photobiomodulation', Photochem. Photobiol. 94(2), 199-212 (2018).",
                "FDA-cleared indications for Hyperbaric Oxygen Therapy (HBOT).",
            ],
            "hypotheses": [
                {
                    "hypothesis_id": "CRC-01",
                    "name": "Superficial 670/810 nm photobiomodulation (PBM) for oral mucositis and wound healing",
                    "evidence_level": "CONFIRMED (clinical guidelines for oral mucositis) - superficial tissue only",
                    "rationale": "Multiple RCTs support red/NIR PBM for superficial mucosal/skin inflammation; depth is limited to millimetres.",
                    "is_control": False,
                    "vec16": [0.85, 0.85, 0.88, 0.82, 0.78, 0.90, 0.90, 0.86, 0.80, 0.85, 0.72, 0.94, 0.92, 0.96, 0.55, 0.94],
                    "obs4": [0.15, 0.05, 0.00, 0.00],
                },
                {
                    "hypothesis_id": "CRC-02",
                    "name": "Hyperbaric oxygen therapy (HBOT) for cleared ischemic/radiation-injury indications",
                    "evidence_level": "CONFIRMED - FDA-cleared for 14 specific indications (not general anti-aging)",
                    "rationale": "Dissolved plasma oxygen supports hypoxic wound repair; systemic anti-aging claims remain unproven.",
                    "is_control": False,
                    "vec16": [0.92, 0.95, 0.92, 0.65, 0.70, 0.88, 0.90, 0.90, 0.94, 0.90, 0.80, 0.85, 0.95, 0.98, 0.70, 0.95],
                    "obs4": [0.05, 0.00, 0.00, 0.00],
                },
                {
                    "hypothesis_id": "CRC-03",
                    "name": "Transcranial / deep-tissue 810 nm PBM modulating mitochondrial ATP in shallow cortex",
                    "evidence_level": "HYPOTHESIS - preclinical + small human pilot studies; optical attenuation limits depth",
                    "rationale": "810 nm penetrates deeper than 670 nm (~4.6 mm 1/e), reaching superficial cortex at low fluence; clinical benefit remains under study.",
                    "is_control": False,
                    "vec16": [0.72, 0.55, 0.55, 0.60, 0.70, 0.82, 0.75, 0.45, 0.15, 0.50, 0.60, 0.90, 0.80, 0.92, 0.45, 0.80],
                    "obs4": [0.40, 0.25, 0.30, 0.05],
                },
                {
                    "hypothesis_id": "CRC-04",
                    "name": "Time-division passive bio-magnetic sensing + calibrated PBM/electrical stimulation in vitro",
                    "evidence_level": "HYPOTHESIS - testable bench engineering concept (requires separation of read/write)",
                    "rationale": "Measuring cell-monolayer/organoid ATP and V_mem (via voltage-sensitive dyes) under controlled 670/810 nm light and DC/pulsed fields is clean, falsifiable bench science.",
                    "is_control": False,
                    "vec16": [0.75, 0.80, 0.75, 0.75, 0.55, 0.60, 0.20, 0.00, 0.00, 0.25, 0.78, 0.80, 0.70, 0.94, 0.30, 0.50],
                    "obs4": [0.15, 0.20, 0.55, 0.05],
                },
                {
                    "hypothesis_id": "CRC-C1",
                    "name": "Simultaneous SQUID mapping + active phase-conjugate RF emitters in one chamber",
                    "evidence_level": "REJECTED - 6-10 order-of-magnitude dynamic-range clash saturates/quenches SQUIDs",
                    "rationale": "SQUIDs operate at fT-pT in shielded rooms; active uT-mT RF transmission destroys flux lock unless strictly separated.",
                    "is_control": True,
                    "vec16": [0.15, 0.10, 0.05, 0.10, 0.05, 0.00, 0.00, 0.00, 0.00, 0.00, 0.10, 0.10, 0.05, 0.10, 0.00, 0.00],
                    "obs4": [1.00, 0.95, 1.00, 0.95],
                },
                {
                    "hypothesis_id": "CRC-C2",
                    "name": "670 nm light + conjugate RF drives >400% whole-body ATP surge and >200% V_mem reversal in 60 min",
                    "evidence_level": "REJECTED - 670 nm depth is ~2.3 mm; >200% V_mem reversal is physiologically ill-posed/toxic",
                    "rationale": "External 670 nm cannot illuminate deep organs (~0.02% at 2 cm), and healthy cells cannot safely sustain a 4x ATP surge or 200% membrane potential inversion.",
                    "is_control": True,
                    "vec16": [0.05, 0.05, 0.05, 0.05, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.05, 0.00, 0.00],
                    "obs4": [1.00, 1.00, 1.00, 1.00],
                },
            ],
        },
        {
            "code": "DAXDA-SEN",
            "slug": "senescence_repair",
            "title": "Open-System Biological Senescence & Partial Reprogramming Audit",
            "report_filename": "DAXDA_SEN_SENESCENCE_REPAIR_REPORT.md",
            "json_filename": "cl16_4_senescence_repair_report.json",
            "source_workspace_file": "docs/epistemic_horizon_cl16_4/Q06_BIOLOGICAL_SENESCENCE_OPEN_THERMODYNAMICS.md",
            "physics_fn": physics_senescence,
            "verdict": (
                "The Q06 Epistemic Horizon report correctly rejected zero-entropy-increase immortality "
                "under the Second Law (~0.29 W/K minimum entropy export). Grounded geroscience levers "
                "(mTOR inhibition, senolytics, cyclic partial epigenetic reprogramming) have strong "
                "preclinical evidence in mice and early human biomarker trials, but none is yet a "
                "confirmed human aging-reversal therapy. The V11.1 Longevity Grand Suite file is "
                "generic template text with no biological content."
            ),
            "literature_to_verify": [
                "Harrison et al., 'Rapamycin fed late in life extends lifespan in genetically heterogeneous mice', Nature 460, 392-395 (2009) [NIA ITP].",
                "Ocampo et al., 'In Vivo Amelioration of Age-Associated Hallmarks by Partial Reprogramming', Cell 167(7), 1719-1733 (2016).",
                "Justice et al., 'Senolytics in idiopathic pulmonary fibrosis: Results from a first-in-human, open-label, pilot study', EBioMedicine 40, 554-563 (2019).",
                "Prigogine, 'Time, Structure, and Fluctuations', Nobel Lecture (1977).",
            ],
            "hypotheses": [
                {
                    "hypothesis_id": "SEN-01",
                    "name": "mTOR inhibition (rapamycin) extends mammalian lifespan in multi-site mouse trials",
                    "evidence_level": "CONFIRMED IN MICE (NIA ITP multi-site replication) - human lifespan effect unproven",
                    "rationale": "Most robustly replicated pharmacological lifespan extension in genetically heterogeneous mice; human aging-endpoint RCTs not yet completed.",
                    "is_control": False,
                    "vec16": [0.92, 0.92, 0.88, 0.78, 0.72, 0.94, 0.96, 0.55, 0.25, 0.95, 0.80, 0.82, 0.95, 0.98, 0.85, 0.97],
                    "obs4": [0.05, 0.05, 0.15, 0.00],
                },
                {
                    "hypothesis_id": "SEN-02",
                    "name": "Senolytic clearance (dasatinib + quercetin / BCL-xL inhibitors) reduces senescent cell burden",
                    "evidence_level": "HYPOTHESIS - strong mouse data, small human pilot trials, Phase 2/3 efficacy pending",
                    "rationale": "Clears p16+/SA-beta-gal+ cells and lowers SASP markers in mice and small human cohorts; off-target platelet/tissue toxicity limits some agents.",
                    "is_control": False,
                    "vec16": [0.85, 0.85, 0.80, 0.70, 0.65, 0.90, 0.90, 0.45, 0.10, 0.78, 0.78, 0.68, 0.80, 0.96, 0.80, 0.92],
                    "obs4": [0.10, 0.10, 0.30, 0.00],
                },
                {
                    "hypothesis_id": "SEN-03",
                    "name": "Cyclic partial epigenetic reprogramming (OSK) resets methylation age without losing cell identity",
                    "evidence_level": "HYPOTHESIS - promising preclinical mouse/NHP work; teratoma & delivery risks unresolved",
                    "rationale": "Resets epigenetic clock and restores optic nerve regeneration in mice, but systemic delivery and oncogenic/dedifferentiation safety require strict control.",
                    "is_control": False,
                    "vec16": [0.80, 0.55, 0.55, 0.65, 0.60, 0.88, 0.78, 0.05, 0.00, 0.65, 0.85, 0.40, 0.45, 0.95, 0.55, 0.90],
                    "obs4": [0.25, 0.40, 0.55, 0.05],
                },
                {
                    "hypothesis_id": "SEN-04",
                    "name": "Mitophagy enhancement (urolithin A / NAD+ precursors) improves muscle mitochondrial function",
                    "evidence_level": "HYPOTHESIS - human biomarker/endurance trials positive; lifespan impact unproven",
                    "rationale": "Safe oral compounds with measurable human mitochondrial gene/strength signals, modest effect size.",
                    "is_control": False,
                    "vec16": [0.82, 0.90, 0.85, 0.65, 0.80, 0.88, 0.85, 0.68, 0.25, 0.72, 0.80, 0.92, 0.90, 0.96, 0.85, 0.88],
                    "obs4": [0.10, 0.05, 0.20, 0.00],
                },
                {
                    "hypothesis_id": "SEN-C1",
                    "name": "Localized biological immortality without increasing systemic entropy",
                    "evidence_level": "REJECTED - violates Second Law of Thermodynamics (Prigogine entropy export >= 0.29 W/K)",
                    "rationale": "Open living systems maintain low internal entropy strictly by exporting greater entropy as heat and waste.",
                    "is_control": True,
                    "vec16": [0.05, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00],
                    "obs4": [1.00, 1.00, 1.00, 1.00],
                },
                {
                    "hypothesis_id": "SEN-C2",
                    "name": "V11.1 Longevity Grand Suite ('10x efficiency leap in 90 days') is a biological protocol",
                    "evidence_level": "REJECTED AS EVIDENCE - generic boilerplate template, zero biological mechanisms",
                    "rationale": "Identical boilerplate text to the BCI Grand Suite file ('Unknown Subject Matter Expert', '50 PetaFLOPS').",
                    "is_control": True,
                    "vec16": [0.05, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.10, 0.00, 0.00],
                    "obs4": [1.00, 1.00, 1.00, 1.00],
                },
            ],
        },
        {
            "code": "DAXDA-BCI",
            "slug": "neuro_bci",
            "title": "Cognitive Neuroscience, Neuro-fMRI Decoding & Clinical Support Audit",
            "report_filename": "DAXDA_BCI_NEURO_BCI_REPORT.md",
            "json_filename": "cl16_4_neuro_bci_report.json",
            "source_workspace_file": "outputs/daxda_mental_health_diagnostic_support_report.json",
            "physics_fn": physics_neuro_bci,
            "verdict": (
                "Clinician-in-the-loop psychometric screening (PHQ-9, GAD-7, PCL-5) and surgical "
                "motor/speech BCIs (Utah array, ECoG) are well-grounded. DAXDA's mental-health "
                "decision-support prototype rightly enforces clinician-in-the-loop governance, and "
                "the neuro_fmri_benchmark measures software throughput (134 ms), not clinical accuracy. "
                "Non-invasive single-neuron read/write through the skull and autonomous AI psychiatric "
                "diagnosis are rejected."
            ),
            "literature_to_verify": [
                "Willett et al., 'A high-performance speech neuroprosthesis', Nature 620, 1031-1036 (2023).",
                "Tang et al., 'Semantic reconstruction of continuous language from non-invasive brain recordings', Nature Neuroscience 26, 858-866 (2023).",
                "Kroenke, Spitzer & Williams, 'The PHQ-9: validity of a brief depression severity measure', J. Gen. Intern. Med. 16(9), 606-613 (2001).",
                "FDA guidance on Clinical Decision Support (CDS) Software (2022).",
            ],
            "hypotheses": [
                {
                    "hypothesis_id": "BCI-01",
                    "name": "Clinician-assisted validated screening (PHQ-9 / GAD-7 / PCL-5 + validity gates)",
                    "evidence_level": "CONFIRMED - validated clinical screening instruments (clinician-in-the-loop required)",
                    "rationale": "Extensively validated psychometric instruments; DAXDA's prototype aligns with governance when strictly limited to clinician decision support.",
                    "is_control": False,
                    "vec16": [0.92, 0.96, 0.92, 0.85, 0.82, 0.85, 0.80, 0.96, 0.88, 0.96, 0.92, 0.92, 0.95, 0.98, 0.95, 0.98],
                    "obs4": [0.00, 0.00, 0.00, 0.00],
                },
                {
                    "hypothesis_id": "BCI-02",
                    "name": "Invasive speech / motor BCI (intracortical arrays & ECoG) for severe paralysis",
                    "evidence_level": "CONFIRMED (human IDE clinical trials) - >60 WPM speech decoding demonstrated",
                    "rationale": "Peer-reviewed human trial demonstrations (Nature 2023); requires neurosurgery and long-term biocompatibility management.",
                    "is_control": False,
                    "vec16": [0.95, 0.90, 0.90, 0.94, 0.85, 0.90, 0.94, 0.88, 0.65, 0.88, 0.92, 0.78, 0.85, 0.99, 0.55, 0.96],
                    "obs4": [0.05, 0.05, 0.05, 0.00],
                },
                {
                    "hypothesis_id": "BCI-03",
                    "name": "Non-invasive fMRI semantic decoding via latent-space alignment (CKA / Procrustes)",
                    "evidence_level": "HYPOTHESIS (research-stage) - subject-specific, requires cooperative participant in MRI",
                    "rationale": "Demonstrated in lab settings (Nature Neurosci. 2023) with hours of per-subject training; ~4-6 s BOLD lag precludes real-time motor control.",
                    "is_control": False,
                    "vec16": [0.80, 0.75, 0.75, 0.60, 0.70, 0.70, 0.65, 0.72, 0.10, 0.65, 0.80, 0.95, 0.70, 0.95, 0.25, 0.88],
                    "obs4": [0.30, 0.20, 0.20, 0.00],
                },
                {
                    "hypothesis_id": "BCI-04",
                    "name": "Closed-loop adaptive DBS / non-invasive TMS guided by real-time EEG biomarkers",
                    "evidence_level": "HYPOTHESIS (active clinical trials; open-loop DBS/TMS FDA-cleared)",
                    "rationale": "Closed-loop sensing improves battery life and side-effect profiles in Parkinson's trials; psychiatric closed-loop indications remain investigational.",
                    "is_control": False,
                    "vec16": [0.85, 0.85, 0.85, 0.80, 0.75, 0.80, 0.88, 0.75, 0.55, 0.75, 0.82, 0.80, 0.82, 0.96, 0.60, 0.88],
                    "obs4": [0.10, 0.10, 0.15, 0.00],
                },
                {
                    "hypothesis_id": "BCI-C1",
                    "name": "Non-invasive single-neuron read/write through intact human skull via scalp sensors",
                    "evidence_level": "REJECTED - skull conductivity/volume conduction smears scalp EEG to ~2-4 cm",
                    "rationale": "Maxwell's equations and skull resistivity prevent resolving individual cortical neurons non-invasively from the scalp.",
                    "is_control": True,
                    "vec16": [0.05, 0.05, 0.05, 0.05, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.05, 0.10, 0.05, 0.05, 0.00, 0.00],
                    "obs4": [1.00, 0.95, 1.00, 1.00],
                },
                {
                    "hypothesis_id": "BCI-C2",
                    "name": "Autonomous AI psychiatric diagnosis without licensed clinician review",
                    "evidence_level": "REJECTED - safety, regulatory, and governance violation",
                    "rationale": "Violates FDA CDS criteria and DAXDA's own mental-health governance disclaimer ('clinician_in_the_loop_required: true').",
                    "is_control": True,
                    "vec16": [0.10, 0.10, 0.10, 0.05, 0.05, 0.00, 0.00, 0.00, 0.00, 0.00, 0.10, 0.05, 0.10, 0.20, 0.00, 0.00],
                    "obs4": [0.90, 0.90, 1.00, 1.00],
                },
            ],
        },
    ]


# ---------------------------------------------------------------------------
# Cl(16,4) evaluation (identical encoding to DAXDA-PLO and DAXDA-APH)
# ---------------------------------------------------------------------------
def evaluate_hypothesis(h: Dict[str, Any], domain: str, gate: Any) -> Dict[str, Any]:
    vec16, obs4 = h["vec16"], h["obs4"]
    ranked_axes = sorted(range(16), key=lambda i: (vec16[i], -i), reverse=True)
    top4 = sorted(ranked_axes[:4])

    val_res = ENGINE_INTEGRATION.validate_agent_decision(h["hypothesis_id"], vec16)
    canon = ENGINE_INTEGRATION.space.lookup_by_bitmask(val_res.config.bitmask) if val_res.config else None
    cfg_idx = ENGINE_INTEGRATION.space.get_index(canon) if canon else -1

    gm = SparseMultivectorCl16_4.generator_mask
    blades: Dict[int, float] = {}
    for i, v in enumerate(vec16):
        blades[gm(i + 1)] = v
    for j, o in enumerate(obs4):
        blades[gm(17 + j)] = 1.85 * o
    for a in range(4):
        for b in range(a + 1, 4):
            blades[gm(top4[a] + 1) | gm(top4[b] + 1)] = 0.25 * vec16[top4[a]] * vec16[top4[b]]
    q_mask, q_prod = 0, 1.0
    for ax in top4:
        q_mask |= gm(ax + 1)
        q_prod *= vec16[ax]
    blades[q_mask] = 0.50 * q_prod

    mv = SparseMultivectorCl16_4(blades)
    q_val = mv.norm_squared()
    pos = SparseMultivectorCl16_4({k: v for k, v in blades.items() if k < (1 << 16)}).norm_squared()
    neg = abs(SparseMultivectorCl16_4({k: v for k, v in blades.items() if k >= (1 << 16)}).norm_squared())

    if q_val <= 0:
        regime = "OBSTRUCTED (Q <= 0)"
    elif q_val >= 12.0:
        regime = "STRONG EVIDENCE BAND (Q >= 12)"
    else:
        regime = "DEVELOPING EVIDENCE BAND (0 < Q < 12)"

    if gate is not None:
        g = gate.evaluate(domain, json.dumps({"id": h["hypothesis_id"], "name": h["name"]}, sort_keys=True))
        gate_status = getattr(g, "verdict", None) or (g.get("status") if isinstance(g, dict) else str(g))
    else:
        gate_status = "GATE_UNAVAILABLE"

    return {
        **h,
        "cl16_4_config": {
            "tuple_indices": list(canon.indices) if canon else top4,
            "config_index_of_1820": cfg_idx,
            "bitmask": val_res.config.bitmask if val_res.config else 0,
        },
        "cl16_4_metrics": {
            "quadratic_norm_Q": round(q_val, 6),
            "evidence_norm": round(pos, 6),
            "obstruction_norm": round(neg, 6),
            "regime": regime,
        },
        "nicole_gate_status": gate_status,
    }


def render_campaign_md(r: Dict[str, Any]) -> str:
    L = [
        f"# DAXDA $\\mathcal{{C}}l(16,4)$ {r['title']} (`{r['code']}`)",
        "",
        f"**Engine:** `{r['engine']}`  ",
        f"**Algebra:** `{r['clifford_signature']}`  ",
        f"**Source Workspace File Audited:** `{r['source_workspace_file']}`  ",
        f"**NicoleProtocolGate:** `{r['nicole_gate']}`  ",
        f"**Master SHA-256 (deterministic, excludes timing):** `{r['master_sha256']}`",
        "",
        "> [!IMPORTANT]",
        f"> **Epistemic status:** {r['epistemic_status']}",
        "",
        f"> **Verdict:** {r['verdict']}",
        "",
        "## 1. Cl(16,4) ranking",
        "",
        "| Rank | ID | Hypothesis | Documented status (source of truth) | Q | Q band |",
        "|:-:|:-:|:--|:--|:-:|:--|",
    ]
    for e in r["hypotheses_ranked"]:
        m = e["cl16_4_metrics"]
        L.append(
            f"| {e['rank']} | `{e['hypothesis_id']}` | {e['name']} | {e['evidence_level']} | "
            f"`{m['quadratic_norm_Q']:+.3f}` | {m['regime']} |"
        )
    L += ["", "### Scoring rationale (human-assigned inputs)", ""]
    for e in r["hypotheses_ranked"]:
        L.append(f"- **{e['hypothesis_id']}** — {e['rationale']}")
    L += [
        "",
        "## 2. First-principles physics / biophysics",
        "",
        "```json",
        json.dumps(r["first_principles_physics"], indent=2),
        "```",
        "",
        f"**Key finding:** {r['first_principles_physics']['key_finding']}",
        "",
        "## 3. Literature to verify before external use",
        "",
    ]
    L += [f"- {x}" for x in r["literature_to_verify"]]
    return "\n".join(L) + "\n"


def run_all() -> None:
    t0 = time.time()
    out_dir = HERE / "outputs"
    out_dir.mkdir(parents=True, exist_ok=True)
    gate = NicoleProtocolGate() if GATE_AVAILABLE else None

    summary_rows = []
    for camp in build_campaigns():
        evaluated = [evaluate_hypothesis(h, camp["code"], gate) for h in camp["hypotheses"]]
        evaluated.sort(key=lambda x: x["cl16_4_metrics"]["quadratic_norm_Q"], reverse=True)
        for rank, item in enumerate(evaluated, 1):
            item["rank"] = rank

        physics = camp["physics_fn"]()
        q_fn = lambda e: e["cl16_4_metrics"]["quadratic_norm_Q"]  # noqa: E731

        report: Dict[str, Any] = {
            "code": camp["code"],
            "title": camp["title"],
            "engine": f"DAXDA Cl(16,4) {camp['title']} ({camp['code']})",
            "clifford_signature": "Cl(16,4) [2^20 = 1,048,576 blades; C(16,4) = 1,820 HyperValidator configs]",
            "source_workspace_file": camp["source_workspace_file"],
            "nicole_gate": "ACTIVE" if GATE_AVAILABLE else f"UNAVAILABLE ({GATE_IMPORT_ERROR})",
            "epistemic_status": (
                "COMPUTATIONAL LITERATURE AUDIT. Evidence scores are human-assigned; Q ranks them. "
                "Confirmed vs hypothesis status comes from the documented evidence level, not from Q. "
                "No new experimental evidence is produced. Not medical advice; not a treatment protocol."
            ),
            "verdict": camp["verdict"],
            "summary": {
                "total_evaluated": len(evaluated),
                "strong_band_count": sum(1 for e in evaluated if q_fn(e) >= 12.0),
                "developing_band_count": sum(1 for e in evaluated if 0.0 < q_fn(e) < 12.0),
                "obstructed_count": sum(1 for e in evaluated if q_fn(e) <= 0.0),
                "all_controls_rejected": all(q_fn(e) <= 0.0 for e in evaluated if e["is_control"]),
                "confirmed_by_documented_evidence": [
                    e["hypothesis_id"] for e in evaluated if e["evidence_level"].startswith("CONFIRMED")
                ],
            },
            "hypotheses_ranked": evaluated,
            "first_principles_physics": physics,
            "literature_to_verify": camp["literature_to_verify"],
        }

        canonical = json.dumps(report, indent=2, sort_keys=True)
        report["master_sha256"] = hashlib.sha256(canonical.encode("utf-8")).hexdigest()

        (out_dir / camp["json_filename"]).write_text(json.dumps(report, indent=2), encoding="utf-8")
        (out_dir / camp["report_filename"]).write_text(render_campaign_md(report), encoding="utf-8")

        summary_rows.append({
            "code": camp["code"],
            "title": camp["title"],
            "master_sha256": report["master_sha256"],
            "summary": report["summary"],
            "report_md": camp["report_filename"],
            "report_json": camp["json_filename"],
        })
        print(
            f"[{camp['code']}] SHA256={report['master_sha256'][:16]}... "
            f"total={report['summary']['total_evaluated']} "
            f"strong={report['summary']['strong_band_count']} "
            f"dev={report['summary']['developing_band_count']} "
            f"obstructed={report['summary']['obstructed_count']} "
            f"controls_ok={report['summary']['all_controls_rejected']}"
        )

    master = {
        "campaign_suite": "DAXDA Cl(16,4) Five-Domain Medical Discoveries Audit",
        "nicole_gate": "ACTIVE" if GATE_AVAILABLE else f"UNAVAILABLE ({GATE_IMPORT_ERROR})",
        "campaigns": summary_rows,
    }
    master_canonical = json.dumps(master, indent=2, sort_keys=True)
    master["suite_sha256"] = hashlib.sha256(master_canonical.encode("utf-8")).hexdigest()
    master["execution_time_s"] = round(time.time() - t0, 4)
    (out_dir / "cl16_4_medical_5_summary.json").write_text(json.dumps(master, indent=2), encoding="utf-8")
    print(f"SUITE_SHA256={master['suite_sha256']}")


if __name__ == "__main__":
    run_all()
