<!--
Copyright 2024-2026 Nicole Bess
SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial

Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
OR a separately executed formal Commercial License Contract with Nicole Bess.
See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.
-->

<!-- DAXDA-DISCLAIMER -->
> **COMPUTATIONAL HYPOTHESIS / GENERATED CONCEPT — NOT CLINICAL DATA.**
> Not reviewed by FDA, an IRB, or a clinician. Not a submitted or accepted regulatory document. No efficacy or safety claim herein is established. See EVIDENCE_STATUS_REGISTER.md (tiers T0/T1).

# DAXDA Electromagnetic Oncology Robotic Lab — Design Document (v0.1, DRAFT)

**Status:** Design proposal. Nothing in this document has been built, purchased, or validated.  
**Scope driver:** [DAXDA_EMO_EM_ONCOLOGY_REPORT.md](../CL16_4_MEDICAL_DISCOVERIES_AUDIT/outputs/DAXDA_EMO_EM_ONCOLOGY_REPORT.md) (`DAXDA-EMO`, SHA-256 `7707e165…`)  
**Verification backbone:** [DUVAST-01](../../../DUVAST_01/README.md)

> [!IMPORTANT]
> The `DAXDA-EMO` audit found that intermediate-frequency alternating electric fields (100–300 kHz TTFields) penetrate tissue cleanly and disrupt mitosis in randomized trials, whereas the Grand Suite's "180° phase-conjugate EM waveform at $f_{\text{res}} = 1/(2\pi\sqrt{L_m C_m})$" fails circuit physics because cell membranes in saline are heavily overdamped RC filters ($Q \sim 10^{-8}$) with no sharp LC resonance. This lab is therefore designed to **test real EM and bioelectric oncology hypotheses at the bench** in 2D/3D cell cultures and perfused tissue phantoms (TTFields parameter optimization, pharmacological $V_{\text{mem}}$ modulation, and a clean falsification test of pulsed-EM extracellular pH shifts). It is not a clinical treatment facility.

> [!CAUTION]
> Human cancer cell culture requires BSL-2 biosafety approval and an institutional biosafety officer. High-voltage electroporation (IRE) and RF generators carry electrical and RF-burn hazards requiring interlocked enclosures. Any animal work requires partner IACUC approval; any human use requires FDA IDE/IND and IRB approval. None of these approvals exist today.

---

## 1. Pre-registered research questions & kill criteria

| ID | Question | Hypothesis | Kill criterion (pre-registered) |
|:--|:--|:--|:--|
| RQ-EMO-1 | Do intermediate-frequency alternating fields (100–300 kHz, 1–3 V/cm) reproduce mitotic arrest and synergy with standard chemotherapeutics in 3D spheroids? | EMO-01 (calibration baseline) | Fails to reproduce published ≥ 25% proliferation reduction vs. temperature-matched control → fix dosimetry before RQ-2/3 |
| RQ-EMO-2 | Does pharmacological ion-channel hyperpolarization ($V_{\text{mem}}$ shift) sensitize tumour spheroids to 200 kHz fields or reduce invasion? | EMO-05 + EMO-01 | No synergistic shift in IC50 or spheroid invasion area (Bliss excess < 10%, $n \ge 3$ cell lines, $\alpha = 0.05$) |
| RQ-EMO-3 | Can tuned non-thermal pulsed EM fields (PEMF) shift extracellular pH from 6.5 toward 7.2 within 4 hours? | EMO-06 / Grand Suite falsifier | Extracellular pH shift < 0.15 units vs. temperature-matched sham after 4 h → cleanly reject hypothesis |
| RQ-EMO-4 | Does temperature-clamped modulated RF (13.56 MHz) show any non-thermal cytotoxicity beyond an identical water-bath thermal profile? | EMO-04 | No viability difference vs. thermal-matched control within ±0.2 °C |

---

## 2. Facility layout

```mermaid
flowchart LR
    A["Zone A: BSL-2 Cell Culture (cabinet, incubators)"] --> B["Zone B: Automation Cell (liquid handler, robot arm, plate hotel)"]
    B --> C["Zone C: Shielded EM Exposure Bay (Faraday enclosure, TTFields/RF/PEMF stages, temp clamp)"]
    C --> B
    B --> D["Zone D: Readout (Seahorse/pH-O2 sensor, high-content imager, plate reader)"]
    D --> E["Zone E: Control & Audit (scheduler, LIMS, DUVAST-LAB node)"]
    C --> E
```

---

## 3. Equipment list (classes & rough cost bands; pending vendor quotes)

| # | Equipment class | Purpose | Spec target | Est. cost band |
|:-:|:--|:--|:--|:--|
| 1 | Programmable arbitrary waveform / RF generators (multi-channel) | Drive 100–300 kHz TTFields, PEMF, and 13.56 MHz RF chambers | 1 Hz–50 MHz, phase-coherent, open SCPI/Python API | \$25k–\$70k |
| 2 | Broadband RF power amplifiers + directional couplers | Controlled field delivery with forward/reflected power logging | 100 kHz–50 MHz, interlocked | \$20k–\$60k |
| 3 | Benchtop Faraday enclosure & custom multi-well electrode inserts | Uniform E-field across culture wells; EMI containment | Calibrated V/cm uniformity ≤ ±10% | \$15k–\$45k |
| 4 | Active Peltier / circulating chiller thermal clamp + fibre-optic thermometry | Isolate non-thermal effects from Joule heating | ±0.15 °C clamp; RF-immune fibre probes | \$15k–\$35k |
| 5 | Extracellular flux / optical pH & O₂ analyzer (e.g., Seahorse / PreSens class) | Direct real-time test of Warburg extracellular acidification (pH) | ±0.02 pH resolution | \$60k–\$180k |
| 6 | Liquid-handling robot + cobot arm + plate hotel | Automated seeding, ion-channel drug dosing, staining, transfers | 8-ch + 96-head, SBS gripper | \$70k–\$300k |
| 7 | Automated CO₂ incubator | Standardized culture between exposures | Robot-accessible door | \$40k–\$100k |
| 8 | High-content confocal imager + multimode plate reader | Mitotic spindles, live/dead, voltage-sensitive dye ($V_{\text{mem}}$), ATP | Multi-channel fluorescence + luminescence | \$180k–\$450k |
| 9 | Class II Biosafety Cabinet | Manual culture & maintenance | Certified annually | \$10k–\$20k |
| 10 | Compute & WORM audit node (DUVAST-LAB) | Scheduler, LIMS, signed receipts, immutable archive | UPS, WORM object store | \$15k–\$40k |

> [!NOTE]
> No "phase-conjugate LC resonance" emitter or THz phonon laser is purchased. Per `DAXDA-EMO` and `DAXDA-PLO`, both are physically obstructed.

---

## 4. Workflow scheduling & controls

```mermaid
sequenceDiagram
    participant PI as PI (human)
    participant LIMS as LIMS / Lock
    participant SCH as Scheduler
    participant LH as Liquid Handler
    participant EM as Shielded EM Bay
    participant RD as pH / Imager
    participant DV as DUVAST-LAB
    PI->>LIMS: Register RQ + kill criterion + random seed
    LIMS->>DV: Pre-registration hash lock
    SCH->>DV: Pre-flight (E-field cal, temp probes, Faraday interlock)
    DV-->>SCH: GO / BLOCK
    SCH->>LH: Seed & dose plates (blinded barcode IDs)
    SCH->>EM: Run EM exposure + matched thermal sham simultaneously
    EM->>DV: Signed waveform, forward/reflected power, temp traces
    SCH->>RD: Continuous pH/O2 + 24/48/72 h imaging & viability
    RD->>DV: Raw vendor files hashed at acquisition
    DV->>PI: Pre-render analysis receipt -> PI sign-off -> RELEASE / BLOCK
```

- **Mandatory paired controls on every run:** (1) temperature-matched thermal sham (identical temperature trace without E-field), (2) unexposed handling control, (3) positive cytotoxic control.
- **Hard time windows:** dosing-to-exposure ±15 min; readout ±30 min; violations auto-flag `PROTOCOL_DEVIATION`.
- **Replication:** ≥ 3 biological replicates across ≥ 2 days and ≥ 2 operators before any result leaves `PRELIMINARY`.

---

## 5. Data capture, audit trail & DUVAST-LAB integration

- **Captured raw streams (hashed at acquisition, WORM ≥ 10 yr):** generator waveforms & forward/reflected power (HDF5), fibre-optic temperature logs (CSV/HDF5), optical pH/O₂ traces, raw OME-TIFF microscopy images, raw plate-reader files, cell-line STR/mycoplasma lineage.
- **Audit trail:** append-only hash-chained `lab_events.jsonl` + electronic signatures (21 CFR Part 11-ready design; not GLP-certified).
- **DUVAST-LAB hooks:** reuses DUVAST-01 `state_machine.py`, `receipt.py` (pre-render seal preventing LLM/text inflation, CAT-13), CAT-15 container reproducibility, CAT-19 tamper checks, and CAT-20 human signatory; adds proposed **CAT-21** (evidence-tier enforcement), **CAT-22** (E-field & thermometry calibration), **CAT-23** (pre-registration lock), **CAT-24** (thermal-sham & positive control completeness), **CAT-25** (raw-data hash linkage), and **CAT-26** (replication gate).

---

## 6. Phased roadmap

| Phase | Est. duration | Deliverable | Exit gate |
|:--|:--|:--|:--|
| 0 | 1–3 mo | PI & BSL-2 approval, quotes, DUVAST-LAB CAT-21..26 coded | Approvals & unit tests pass |
| 1 | 3–6 mo | Shielded EM bay + thermal clamp; RQ-EMO-1 baseline | Reproduces ≥ 25% 200 kHz arrest within ±0.15 °C |
| 2 | 6–9 mo | RQ-EMO-3 & RQ-EMO-4 (pH & non-thermal RF falsifiers) | Clean positive or published negative |
| 3 | 9–15 mo | Automation cell + RQ-EMO-2 ($V_{\text{mem}}$ + TTFields screen) | Replicated synergy or clean kill |
