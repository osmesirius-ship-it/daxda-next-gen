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

# DAXDA Cellular Regeneration (PBM & Bioelectric) Robotic Lab — Design Document (v0.1, DRAFT)

**Status:** Design proposal. Nothing in this document has been built, purchased, or validated.  
**Scope driver:** [DAXDA_CRC_CELLULAR_REGEN_REPORT.md](../CL16_4_MEDICAL_DISCOVERIES_AUDIT/outputs/DAXDA_CRC_CELLULAR_REGEN_REPORT.md) (`DAXDA-CRC`, SHA-256 `15e01c21…`)  
**Verification backbone:** [DUVAST-01](../../../DUVAST_01/README.md)

> [!IMPORTANT]
> The `DAXDA-CRC` audit confirmed that superficial 670/810 nm photobiomodulation (PBM) and indication-specific hyperbaric oxygen are real clinical tools, whereas the "Elysium Bed" claim (simultaneous SQUID mapping + active phase-conjugate RF + 670 nm LEDs driving >400% ATP and >200% $V_{\text{mem}}$ reversal in 60 min) is physically obstructed: 670 nm penetration depth is ~2.3 mm (~0.02% at 2 cm), and active RF fields saturate/quench superconducting SQUIDs by 6–10 orders of magnitude. This lab therefore tests **calibrated 670/810 nm PBM + controlled bioelectric stimulation** on 2D cell monolayers and 3D skin/tissue equivalents, using optical voltage-sensitive dyes and calibrated radiometry rather than an incompatible whole-body SQUID chamber.

> [!CAUTION]
> High-power 670/810 nm LED/laser arrays require Class 3B/4 laser-safety interlocks, wavelength-rated eyewear, and a designated Laser Safety Officer (LSO). Human primary fibroblasts/keratinocytes require BSL-2 approval. No human chamber or patient exposure is in scope.

---

## 1. Pre-registered research questions & kill criteria

| ID | Question | Hypothesis | Kill criterion (pre-registered) |
|:--|:--|:--|:--|
| RQ-CRC-1 | What is the true biphasic dose-response (0.5–50 J/cm²) of 670 nm and 810 nm PBM on intracellular ATP and cytochrome c oxidase activity in primary human fibroblasts? | CRC-01 / CRC-03 | ATP change < 15% over dark thermal-matched control across all fluences ($n \ge 3$ donors) |
| RQ-CRC-2 | Does 670 nm + pulsed DC/low-frequency electric field stimulation produce additive/synergistic $V_{\text{mem}}$ modulation (measured via DiBAC4(3) / FluoVolt) and scratch-wound closure? | CRC-04 | No statistically significant improvement over PBM alone or field alone ($\alpha = 0.05$) |
| RQ-CRC-3 | How rapidly does 670 nm vs. 810 nm PBM effect attenuate through 2 mm, 5 mm, and 10 mm tissue-mimicking optical phantoms placed above the culture plate? | Optical depth validation | Confirms diffusion-model attenuation curve; sets hard depth boundary for any future device |

---

## 2. Facility layout

```mermaid
flowchart LR
    A["Zone A: BSL-2 Tissue Culture (fibroblasts, keratinocytes, 3D skin models)"] --> B["Zone B: Automation Cell (liquid handler, robot arm, plate hotel)"]
    B --> C["Zone C: Interlocked Optical + Bioelectric Bay (670/810 nm array, power meter, temp clamp)"]
    C --> B
    B --> D["Zone D: Readout (live-cell fluorescence imager for V_mem, ATP/ROS plate reader)"]
    D --> E["Zone E: Control & Audit (scheduler, LIMS, DUVAST-LAB node)"]
    C --> E
```

---

## 3. Equipment list (classes & rough cost bands; pending vendor quotes)

| # | Equipment class | Purpose | Spec target | Est. cost band |
|:-:|:--|:--|:--|:--|
| 1 | Calibrated 670 nm & 810 nm multi-well LED/diode illumination array | Independent per-well irradiance & pulse control | 1–100 mW/cm², ±5% well uniformity, interlocked | \$15k–\$45k |
| 2 | NIST-traceable optical power meter + spectrometer | Daily irradiance & center-wavelength verification | 400–1100 nm calibrated | \$5k–\$15k |
| 3 | Low-frequency bioelectric plate stimulator (biphasic DC/AC) | Controlled mV/mm electric fields across wells | Galvanically isolated, current-monitored | \$10k–\$30k |
| 4 | Active thermal stage + IR / fibre-optic thermometry | Enforce temperature-matched dark controls | ±0.15 °C clamp | \$10k–\$25k |
| 5 | Calibrated optical tissue phantoms (2, 5, 10 mm) | Measure real depth attenuation ($\mu_a, \mu_s'$) | Verified optical properties | \$3k–\$10k |
| 6 | Liquid-handling robot + cobot arm + automated incubator | Seeding, scratch-wound creation, dye loading, transfers | SBS format, HEPA enclosure | \$110k–\$320k |
| 7 | Live-cell high-content imager (environmental chamber) | Time-lapse wound closure, $V_{\text{mem}}$ dyes (FluoVolt/DiBAC4(3)), MitoTracker | 37 °C / 5% CO₂, 4-channel | \$180k–\$400k |
| 8 | Multimode luminescence/fluorescence plate reader | Intracellular ATP, ROS (DCFDA), cell viability | 96/384-well | \$30k–\$80k |
| 9 | Class II Biosafety Cabinet + Laser Safety Interlocks | Culture & LSO compliance | Certified annually | \$15k–\$30k |
| 10 | Compute & WORM audit node (DUVAST-LAB) | Scheduler, LIMS, receipts, immutable archive | UPS, WORM store | \$15k–\$40k |

> [!NOTE]
> A 128-channel superconducting SQUID array and hyperbaric chamber are **deliberately omitted** from Phase 1–3. They cannot co-operate with active RF emitters and are unnecessary to test cellular ATP and $V_{\text{mem}}$ physics.

---

## 4. Workflow scheduling & controls

```mermaid
sequenceDiagram
    participant PI as PI (human)
    participant LIMS as LIMS / Lock
    participant SCH as Scheduler
    participant OPT as Optical/Bioelectric Bay
    participant IMG as Live-Cell Imager
    participant DV as DUVAST-LAB
    PI->>LIMS: Register fluence/field matrix + kill criterion
    LIMS->>DV: Lock protocol hash
    SCH->>DV: Pre-flight (power meter check ±5%, interlock closed, temp clamp)
    DV-->>SCH: GO / BLOCK
    SCH->>OPT: Expose blinded plates + dark thermal-matched sham wells
    OPT->>DV: Signed irradiance, wavelength, current, temperature logs
    SCH->>IMG: Measure V_mem (0-60 min), ATP (1/6/24 h), wound closure (0-48 h)
    IMG->>DV: Hash raw OME-TIFF & ATP files at acquisition
    DV->>PI: Pre-render analysis receipt -> PI review -> RELEASE / BLOCK
```

- **Mandatory controls on every plate:** dark thermal-matched sham, untreated control, FCCP/oligomycin (mitochondrial ATP/membrane-potential positive controls), valinomycin/KCl ($V_{\text{mem}}$ calibration controls).
- **Replication:** ≥ 3 primary human donor cell lots across ≥ 2 days.

---

## 5. Data capture, audit trail & DUVAST-LAB integration

- **Captured raw streams (WORM ≥ 10 yr):** calibrated power-meter logs, spectral verification files, well temperature traces, raw OME-TIFF time-lapse movies, raw ATP/ROS readouts, donor lot metadata.
- **Audit trail:** hash-chained `lab_events.jsonl` + electronic signatures.
- **DUVAST-LAB hooks:** reuses DUVAST-01 state machine, CAT-13 pre-render receipts, CAT-15/19/20; enforces **CAT-21** (evidence tier), **CAT-22** (optical power meter & thermometry calibration), **CAT-23** (pre-registration), **CAT-24** (dark thermal-sham & FCCP/valinomycin control check), **CAT-25** (raw-data hash linkage), and **CAT-26** (multi-donor replication).

---

## 6. Phased roadmap

| Phase | Est. duration | Deliverable | Exit gate |
|:--|:--|:--|:--|
| 0 | 1–3 mo | Photobiology PI, BSL-2 & LSO approvals, DUVAST-LAB CAT-21..26 coded | Approvals in hand |
| 1 | 3–6 mo | RQ-CRC-1 670/810 nm ATP dose-response curve + thermal sham | Reproducible biphasic curve or clean null |
| 2 | 6–9 mo | RQ-CRC-3 optical phantom depth-attenuation verification | Matches diffusion model within ±20% |
| 3 | 9–15 mo | RQ-CRC-2 combined PBM + bioelectric wound/V_mem screen | Replicated synergy or clean kill |
