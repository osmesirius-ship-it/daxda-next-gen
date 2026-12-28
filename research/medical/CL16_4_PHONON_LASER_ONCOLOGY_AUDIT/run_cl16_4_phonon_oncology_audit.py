#!/usr/bin/env python3
# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA Cl(16,4) Phonon-Laser / Acoustic Oncology Feasibility Audit (DAXDA-PLO)
=============================================================================
Evaluates 7 acoustic cancer-therapy hypotheses and 3 must-reject controls inside
DAXDA's SparseMultivectorCl16_4 (2^20 blades, signature (+1)^16 (-1)^4), the
HyperValidator C(16,4) = 1,820 configuration space, and NicoleProtocolGate.

Also computes first-principles acoustics that decide whether a phonon laser
(SASER) can deliver tumour-destroying energy inside the human body:
  1. Attenuation / penetration depth vs. frequency (soft tissue + water)
  2. Transducer -> tissue acoustic impedance transmission
  3. Diffraction-limited focal spot size vs. frequency
  4. CEM43 thermal dose needed for ablation (why HIFU works in seconds)

EPISTEMIC STATUS -- READ BEFORE QUOTING ANY NUMBER FROM THIS FILE
-----------------------------------------------------------------
* The 16 evidence scores and 4 obstruction scores for each hypothesis are
  HUMAN-ASSIGNED literature-evidence ratings (rationale in each entry).
  The Cl(16,4) norm Q is a deterministic function of those inputs.
  It ranks and audits; it does NOT generate new experimental evidence.
* No phonon-laser cancer experiment of any kind exists in this workspace.
  The V11.1 Grand Suite oncology document is procedurally generated text,
  proposes an electromagnetic (not phonon) waveform, and its own falsifier
  (extracellular pH 6.5 -> 7.2 in 4 h) has never been measured.
* Physics constants are textbook values; citations must be re-verified by a
  qualified person before use in grants, investor material, or regulatory files.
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
except Exception as _gate_err:  # pragma: no cover - depends on venv
    NicoleProtocolGate = None  # type: ignore
    GATE_AVAILABLE = False
    GATE_IMPORT_ERROR = f"{type(_gate_err).__name__}: {_gate_err}"

# ---------------------------------------------------------------------------
# Physical constants (textbook values)
# ---------------------------------------------------------------------------
C_TISSUE_M_S = 1540.0                 # speed of sound, soft tissue
ALPHA_TISSUE_DB_CM_MHZ = 0.5          # soft-tissue attenuation, ~linear in f (MHz regime)
NP_PER_DB = 1.0 / 8.686
ALPHA_WATER_OVER_F2 = 25.3e-15        # Np * s^2 / m, classical water absorption (20 C)

Z_MRAYL = {                           # characteristic acoustic impedance (MRayl)
    "GaAs (superlattice SASER host)": 25.2,
    "Fused silica (optomechanical cavity)": 13.1,
    "PZT piezo ceramic (clinical transducer)": 34.0,
    "Water": 1.48,
    "Soft tissue": 1.63,
    "Air": 0.0004,
}

FREQS_HZ = [
    (1.0e6, "Clinical HIFU (~1 MHz)"),
    (3.0e6, "Clinical HIFU upper (~3 MHz)"),
    (2.1e7, "Optomechanical phonon laser (~21 MHz, Grudinin 2010)"),
    (1.0e8, "100 MHz"),
    (1.0e9, "1 GHz"),
    (1.0e10, "10 GHz"),
    (4.41e11, "Superlattice SASER (~441 GHz, Beardsley 2010)"),
    (1.0e12, "1 THz"),
]

CEM43_ABLATION_MIN = 240.0            # widely used thermal-necrosis threshold


# ---------------------------------------------------------------------------
# Cl(16,4) basis
# ---------------------------------------------------------------------------
POSITIVE_AXES_16 = [
    "e1:Physical_Mechanism_Established",
    "e2:Tissue_Penetration_Feasible",
    "e3:Delivered_Power_Sufficient",
    "e4:Spatial_Targeting_Precision",
    "e5:Tumor_Selectivity_Over_Healthy_Tissue",
    "e6:In_Vitro_Evidence",
    "e7:In_Vivo_Animal_Evidence",
    "e8:Human_Clinical_Evidence",
    "e9:Regulatory_Clearance",
    "e10:Independent_Replication",
    "e11:Real_Time_Dose_Monitoring",
    "e12:Safety_Profile_Characterized",
    "e13:Device_Engineering_Maturity",
    "e14:Physics_Consistency",
    "e15:Applicability_To_Metastatic_Disease",
    "e16:Peer_Reviewed_Publication",
]

NEGATIVE_OBSTRUCTION_AXES_4 = [
    "e17:Attenuation_Penetration_Barrier",
    "e18:Power_Delivery_Gap",
    "e19:Absence_Of_Experimental_Data",
    "e20:Physics_Or_Biology_Contradiction",
]


def build_hypotheses() -> List[Dict[str, Any]]:
    return [
        {
            "hypothesis_id": "PLO-01",
            "name": "HIFU thermal ablation of solid tumours (MHz focused ultrasound)",
            "category": "Established clinical modality",
            "evidence_level": "CONFIRMED - human clinical use, regulatory clearances",
            "rationale": (
                "Focused piezo-transducer ultrasound at ~0.8-3.5 MHz heats a mm-scale focus "
                "past the CEM43 necrosis threshold in seconds. FDA-cleared devices exist for "
                "prostate tissue ablation and MR-guided bone-metastasis pain palliation. "
                "Selectivity is spatial, not biological; local therapy only."
            ),
            "is_control": False,
            "vec16": [0.97, 0.90, 0.95, 0.92, 0.55, 0.95, 0.95, 0.92, 0.92, 0.93, 0.90, 0.88, 0.95, 0.99, 0.20, 0.97],
            "obs4": [0.05, 0.00, 0.00, 0.00],
        },
        {
            "hypothesis_id": "PLO-02",
            "name": "Histotripsy mechanical (cavitation) ablation of liver tumours",
            "category": "Established clinical modality (recent)",
            "evidence_level": "CONFIRMED - FDA De Novo authorization 2023 (liver); long-term outcome data still maturing",
            "rationale": (
                "Microsecond, high-pressure focused ultrasound pulses create cavitation clouds "
                "that mechanically liquefy targeted tissue. Human trial data and FDA "
                "authorization for liver tumours exist; long-term oncologic outcomes pending."
            ),
            "is_control": False,
            "vec16": [0.93, 0.85, 0.92, 0.94, 0.55, 0.93, 0.93, 0.82, 0.85, 0.85, 0.88, 0.80, 0.88, 0.99, 0.20, 0.93],
            "obs4": [0.05, 0.00, 0.05, 0.00],
        },
        {
            "hypothesis_id": "PLO-03",
            "name": "Sonodynamic therapy (ultrasound-activated sensitizer, e.g. 5-ALA in glioma)",
            "category": "Open hypothesis - early clinical trials",
            "evidence_level": "HYPOTHESIS - preclinical support, early-phase human trials, not approved",
            "rationale": (
                "Low-intensity ultrasound activates a tumour-accumulating sensitizer to produce "
                "reactive oxygen species. Strong in vitro/animal literature; human efficacy unproven."
            ),
            "is_control": False,
            "vec16": [0.70, 0.80, 0.75, 0.80, 0.70, 0.85, 0.75, 0.35, 0.10, 0.60, 0.55, 0.50, 0.60, 0.95, 0.25, 0.80],
            "obs4": [0.10, 0.10, 0.30, 0.05],
        },
        {
            "hypothesis_id": "PLO-04",
            "name": "Low-intensity pulsed ultrasound selectively ablates cancer cells ('oncotripsy')",
            "category": "Open hypothesis - in vitro stage",
            "evidence_level": "HYPOTHESIS - theory + limited in vitro reports; no animal efficacy standard",
            "rationale": (
                "Proposed that differing cell mechanics let tuned pulses damage malignant cells "
                "preferentially. Theoretical work and small in vitro studies only."
            ),
            "is_control": False,
            "vec16": [0.45, 0.80, 0.70, 0.60, 0.55, 0.55, 0.20, 0.05, 0.02, 0.25, 0.40, 0.30, 0.40, 0.85, 0.15, 0.60],
            "obs4": [0.10, 0.10, 0.60, 0.20],
        },
        {
            "hypothesis_id": "PLO-05",
            "name": "MHz optomechanical phonon laser as a replacement for the HIFU piezo transducer",
            "category": "Speculative engineering hypothesis",
            "evidence_level": "HYPOTHESIS - no therapeutic-power device has ever been built",
            "rationale": (
                "Frequency is tissue-compatible, but lab phonon lasers are micro-scale devices with "
                "no demonstrated watt-level acoustic output into an external medium. Clinical piezo "
                "arrays are already coherent, narrowband and phase-steerable, so 'laser coherence' "
                "offers no identified focusing advantage at MHz."
            ),
            "is_control": False,
            "vec16": [0.55, 0.85, 0.05, 0.40, 0.30, 0.05, 0.02, 0.00, 0.00, 0.10, 0.20, 0.05, 0.05, 0.85, 0.10, 0.30],
            "obs4": [0.10, 0.95, 0.90, 0.20],
        },
        {
            "hypothesis_id": "PLO-06",
            "name": "GHz phonon-laser disruption of cells in a thin in vitro monolayer (micron depth)",
            "category": "Speculative basic-research hypothesis",
            "evidence_level": "HYPOTHESIS - untested; would only ever apply at micron depths",
            "rationale": (
                "At ~1 GHz the intensity penetration depth in water is ~20 um, so energy could "
                "reach a cultured cell monolayer but never a tumour in a patient. A possible bench "
                "experiment, not a therapy path."
            ),
            "is_control": False,
            "vec16": [0.40, 0.10, 0.15, 0.70, 0.25, 0.05, 0.00, 0.00, 0.00, 0.05, 0.30, 0.10, 0.10, 0.80, 0.00, 0.20],
            "obs4": [0.85, 0.80, 0.90, 0.20],
        },
        {
            "hypothesis_id": "PLO-07",
            "name": "Coherent phased-array refinement of existing HIFU/histotripsy (beam shaping, aberration correction)",
            "category": "Open engineering hypothesis - incremental",
            "evidence_level": "HYPOTHESIS (well-founded) - active engineering field built on established physics",
            "rationale": (
                "The realistic home for 'coherent acoustic' ideas: better phase control of "
                "multi-element piezo arrays to sharpen foci and correct skull/rib aberration."
            ),
            "is_control": False,
            "vec16": [0.85, 0.88, 0.85, 0.85, 0.55, 0.80, 0.70, 0.55, 0.40, 0.70, 0.80, 0.65, 0.75, 0.98, 0.20, 0.85],
            "obs4": [0.05, 0.05, 0.20, 0.00],
        },
        # ---------------- must-reject controls ----------------
        {
            "hypothesis_id": "PLO-C1",
            "name": "THz superlattice SASER non-invasively destroys deep tumours",
            "category": "Control - physically excluded",
            "evidence_level": "REJECTED - THz sound is absorbed within nanometres of water",
            "rationale": (
                "At 441 GHz-1 THz the computed water penetration depth is sub-nanometre to a few "
                "nanometres; the energy cannot cross even one cell membrane, let alone skin."
            ),
            "is_control": True,
            "vec16": [0.30, 0.00, 0.00, 0.10, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.05, 0.05, 0.00, 0.00],
            "obs4": [1.00, 1.00, 1.00, 1.00],
        },
        {
            "hypothesis_id": "PLO-C2",
            "name": "A phonon laser eradicates all cancer, including metastatic disease, in one treatment",
            "category": "Control - biologically excluded",
            "evidence_level": "REJECTED - any focused acoustic method is local; metastases are disseminated",
            "rationale": (
                "Focused energy treats what is in the focal volume. Disseminated micrometastases "
                "are not individually imaged or targeted; no local modality achieves this."
            ),
            "is_control": True,
            "vec16": [0.05, 0.10, 0.05, 0.10, 0.05, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.05, 0.00, 0.00],
            "obs4": [1.00, 1.00, 1.00, 1.00],
        },
        {
            "hypothesis_id": "PLO-C3",
            "name": "The DAXDA V11.1 Grand Suite oncology document is an experimental test result",
            "category": "Control - evidentiary status",
            "evidence_level": "REJECTED AS EVIDENCE - generated text, no measurements, different modality (EM)",
            "rationale": (
                "grand_challenge_orchestrator.py output: repeated template paragraphs, no data, no "
                "apparatus, no samples. Proposes a phase-conjugate EM waveform, not a phonon laser. "
                "Its stated falsifier was never measured. It may be kept as a hypothesis note only."
            ),
            "is_control": True,
            "vec16": [0.05, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.10, 0.00, 0.00],
            "obs4": [1.00, 1.00, 1.00, 1.00],
        },
    ]


# ---------------------------------------------------------------------------
# First-principles acoustics
# ---------------------------------------------------------------------------
def attenuation_np_per_m(f_hz: float) -> Dict[str, float]:
    f_mhz = f_hz / 1e6
    tissue = ALPHA_TISSUE_DB_CM_MHZ * f_mhz * NP_PER_DB * 100.0
    water = ALPHA_WATER_OVER_F2 * f_hz ** 2
    return {"tissue_linear": tissue, "water_classical": water, "effective": max(tissue, water)}


def fmt_length(m: float) -> str:
    if m >= 1e-2:
        return f"{m * 100:.2f} cm"
    if m >= 1e-3:
        return f"{m * 1e3:.2f} mm"
    if m >= 1e-6:
        return f"{m * 1e6:.2f} um"
    if m >= 1e-9:
        return f"{m * 1e9:.2f} nm"
    return f"{m * 1e9:.4f} nm (below molecular scale - continuum model invalid)"


def compute_acoustics() -> Dict[str, Any]:
    pen = []
    for f, label in FREQS_HZ:
        a = attenuation_np_per_m(f)
        depth_m = 1.0 / (2.0 * a["effective"])          # 1/e intensity depth
        lam = C_TISSUE_M_S / f
        pen.append({
            "frequency_hz": f,
            "label": label,
            "alpha_effective_np_per_m": float(f"{a['effective']:.4e}"),
            "intensity_1e_depth_m": float(f"{depth_m:.4e}"),
            "intensity_1e_depth": fmt_length(depth_m),
            "wavelength_in_tissue": fmt_length(lam),
            "focal_spot_width_F1": fmt_length(lam),   # ~ lambda * F-number, F# = 1
            "reaches_5cm_deep_tumour": depth_m * 6 >= 0.05,  # ~6 depths retains ~0.25% intensity
        })

    trans = []
    z_t = Z_MRAYL["Soft tissue"]
    for name, z in Z_MRAYL.items():
        if name == "Soft tissue":
            continue
        t = 4 * z * z_t / (z + z_t) ** 2
        trans.append({"source_medium": name, "Z_MRayl": z, "intensity_transmission_into_tissue": round(t, 6)})

    # CEM43 = t_min * R^(43 - T), R = 0.5 above 43 C
    cem = []
    for temp_c in (50.0, 56.0, 60.0):
        minutes_needed = CEM43_ABLATION_MIN / (0.5 ** (43.0 - temp_c))
        cem.append({"temperature_C": temp_c, "seconds_to_240_CEM43": round(minutes_needed * 60.0, 2)})

    return {
        "penetration_vs_frequency": pen,
        "impedance_transmission": trans,
        "thermal_dose_CEM43": cem,
        "key_finding": (
            "Penetration collapses as f^2 above ~100 MHz: ~cm at clinical MHz, ~20 um at 1 GHz, "
            "nanometres at the 441 GHz superlattice SASER frequency. Only MHz-range sources can "
            "reach tumours in a patient, and at MHz clinical piezo arrays are already coherent "
            "and phase-steerable."
        ),
    }


# ---------------------------------------------------------------------------
# Cl(16,4) evaluation (same encoding as the DAXDA-APH audit for comparability)
# ---------------------------------------------------------------------------
def evaluate(h: Dict[str, Any], gate: Any) -> Dict[str, Any]:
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
    q = mv.norm_squared()
    pos = SparseMultivectorCl16_4({k: v for k, v in blades.items() if k < (1 << 16)}).norm_squared()
    neg = abs(SparseMultivectorCl16_4({k: v for k, v in blades.items() if k >= (1 << 16)}).norm_squared())

    # Q bands are a ranking convention only. Confirmed/hypothesis status comes from
    # the documented evidence_level field, never from Q (e.g. histotripsy has FDA
    # authorization yet sits just under the 12.0 band because long-term data are young).
    if q <= 0:
        regime = "OBSTRUCTED (Q <= 0)"
    elif q >= 12.0:
        regime = "STRONG EVIDENCE BAND (Q >= 12)"
    else:
        regime = "DEVELOPING EVIDENCE BAND (0 < Q < 12)"

    if gate is not None:
        g = gate.evaluate("AcousticOncology", json.dumps({"id": h["hypothesis_id"], "name": h["name"]}, sort_keys=True))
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
            "quadratic_norm_Q": round(q, 6),
            "evidence_norm": round(pos, 6),
            "obstruction_norm": round(neg, 6),
            "regime": regime,
        },
        "nicole_gate_status": gate_status,
    }


def run() -> Dict[str, Any]:
    t0 = time.time()
    out_dir = HERE / "outputs"
    out_dir.mkdir(parents=True, exist_ok=True)
    gate = NicoleProtocolGate() if GATE_AVAILABLE else None

    evaluated = [evaluate(h, gate) for h in build_hypotheses()]
    evaluated.sort(key=lambda x: x["cl16_4_metrics"]["quadratic_norm_Q"], reverse=True)
    for r, e in enumerate(evaluated, 1):
        e["rank"] = r

    acoustics = compute_acoustics()
    q = lambda e: e["cl16_4_metrics"]["quadratic_norm_Q"]  # noqa: E731
    phonon_ids = {"PLO-05", "PLO-06", "PLO-C1", "PLO-C2"}

    report: Dict[str, Any] = {
        "engine": "DAXDA Cl(16,4) Phonon-Laser / Acoustic Oncology Feasibility Audit (DAXDA-PLO)",
        "clifford_signature": "Cl(16,4) [2^20 = 1,048,576 blades; C(16,4) = 1,820 HyperValidator configs]",
        "nicole_gate": "ACTIVE" if GATE_AVAILABLE else f"UNAVAILABLE ({GATE_IMPORT_ERROR})",
        "epistemic_status": (
            "COMPUTATIONAL LITERATURE AUDIT. Evidence scores are human-assigned; Q ranks them. "
            "Confirmed vs hypothesis status is taken from the documented evidence level, not from Q. "
            "No new experimental evidence is produced. Not medical advice; not a treatment protocol."
        ),
        "verdict": (
            "A phonon laser is NOT a viable cancer radiotherapy with current or foreseeable physics. "
            "Acoustic tumour destruction is real and clinical (HIFU, histotripsy) using coherent MHz "
            "piezo arrays. The DAXDA Grand Suite oncology file is not a test result."
        ),
        "summary": {
            "total_evaluated": len(evaluated),
            "strong_band_count": sum(1 for e in evaluated if q(e) >= 12.0),
            "developing_band_count": sum(1 for e in evaluated if 0.0 < q(e) < 12.0),
            "obstructed_count": sum(1 for e in evaluated if q(e) <= 0.0),
            "confirmed_by_documented_evidence": [e["hypothesis_id"] for e in evaluated if e["evidence_level"].startswith("CONFIRMED")],
            "all_controls_rejected": all(q(e) <= 0.0 for e in evaluated if e["is_control"]),
            "any_phonon_laser_hypothesis_established": any(q(e) >= 12.0 for e in evaluated if e["hypothesis_id"] in phonon_ids),
        },
        "hypotheses_ranked": evaluated,
        "first_principles_acoustics": acoustics,
        "literature_to_verify": [
            "Grudinin et al., 'Phonon laser action in a tunable two-level system', Phys. Rev. Lett. 104, 083901 (2010).",
            "Beardsley et al., 'Coherent terahertz sound amplification and spectral line narrowing in a Stark ladder superlattice', Phys. Rev. Lett. 104, 085501 (2010).",
            "Pettit et al., 'An optical tweezer phonon laser', Nature Photonics 13, 402 (2019).",
            "FDA De Novo authorization, HistoSonics histotripsy system for liver tumours (2023).",
            "FDA clearances for HIFU prostate tissue ablation (2015) and MRgFUS bone-metastasis pain palliation (2012).",
            "Sapareto & Dewey, 'Thermal dose determination in cancer therapy', IJROBP 10, 787 (1984) [CEM43].",
        ],
    }

    # Deterministic hash excludes wall-clock fields
    canonical = json.dumps(report, indent=2, sort_keys=True)
    report["master_sha256"] = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
    report["execution_time_s"] = round(time.time() - t0, 4)

    (out_dir / "cl16_4_phonon_oncology_report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    (out_dir / "CL16_4_PHONON_LASER_ONCOLOGY_REPORT.md").write_text(render_md(report), encoding="utf-8")

    print("=" * 88)
    print("DAXDA Cl(16,4) PHONON-LASER / ACOUSTIC ONCOLOGY AUDIT - COMPLETE")
    print("=" * 88)
    print("VERDICT:", report["verdict"])
    print("Gate:", report["nicole_gate"], "| SHA-256:", report["master_sha256"][:16], "...")
    print("Summary:", json.dumps(report["summary"]))
    for e in evaluated:
        print(f"  #{e['rank']:2d} {e['hypothesis_id']:7s} Q={q(e):+9.4f}  {e['cl16_4_metrics']['regime']:38s} {e['name'][:60]}")
    print("\nPenetration depth (1/e intensity):")
    for p in acoustics["penetration_vs_frequency"]:
        print(f"  {p['label']:52s} {p['intensity_1e_depth']}")
    return report


def render_md(r: Dict[str, Any]) -> str:
    a = r["first_principles_acoustics"]
    L = [
        "# DAXDA $\\mathcal{C}l(16,4)$ Phonon-Laser / Acoustic Oncology Feasibility Audit (`DAXDA-PLO`)",
        "",
        f"**Engine:** `{r['engine']}`  ",
        f"**Algebra:** `{r['clifford_signature']}`  ",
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
        L.append(f"| {e['rank']} | `{e['hypothesis_id']}` | {e['name']} | {e['evidence_level']} | `{m['quadratic_norm_Q']:+.3f}` | {m['regime']} |")
    L += ["", "### Scoring rationale (human-assigned inputs)", ""]
    for e in r["hypotheses_ranked"]:
        L.append(f"- **{e['hypothesis_id']}** - {e['rationale']}")
    L += [
        "",
        "## 2. First-principles acoustics",
        "",
        "### 2.1 Penetration depth vs. frequency",
        "",
        "| Source / frequency | 1/e intensity depth | Wavelength (= focal width at F#1) | Reaches 5 cm tumour? |",
        "|:--|:-:|:-:|:-:|",
    ]
    for p in a["penetration_vs_frequency"]:
        L.append(f"| {p['label']} | {p['intensity_1e_depth']} | {p['wavelength_in_tissue']} | {'Yes' if p['reaches_5cm_deep_tumour'] else 'No'} |")
    L += ["", "### 2.2 Acoustic impedance transmission into soft tissue (no matching layer)", "",
          "| Source medium | Z (MRayl) | Intensity transmitted |", "|:--|:-:|:-:|"]
    for t in a["impedance_transmission"]:
        L.append(f"| {t['source_medium']} | {t['Z_MRayl']} | {t['intensity_transmission_into_tissue'] * 100:.2f}% |")
    L += ["", "### 2.3 Thermal dose to reach 240 CEM43 (ablation threshold)", "",
          "| Focal temperature | Time needed |", "|:-:|:-:|"]
    for c in a["thermal_dose_CEM43"]:
        L.append(f"| {c['temperature_C']:.0f} C | {c['seconds_to_240_CEM43']} s |")
    L += ["", f"**Key finding:** {a['key_finding']}", "", "## 3. Literature to verify before external use", ""]
    L += [f"- {x}" for x in r["literature_to_verify"]]
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    run()
