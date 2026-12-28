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

# DAXDA Cognitive Neuroscience, BCI & Clinical Support Validation Lab — Design Document (v0.1, DRAFT)

**Status:** Design proposal. Nothing in this document has been built, purchased, or validated.  
**Scope driver:** [DAXDA_BCI_NEURO_BCI_REPORT.md](../CL16_4_MEDICAL_DISCOVERIES_AUDIT/outputs/DAXDA_BCI_NEURO_BCI_REPORT.md) (`DAXDA-BCI`, SHA-256 `101da5c8…`)  
**Verification backbone:** [DUVAST-01](../../../DUVAST_01/README.md)

> [!IMPORTANT]
> The `DAXDA-BCI` audit confirmed that clinician-assisted psychometric screening (PHQ-9, GAD-7, PCL-5) and surgical motor/speech BCIs are well-grounded, whereas autonomous AI psychiatric diagnosis and non-invasive single-neuron read/write through the skull are rejected. It also flagged that `neuro_fmri_benchmark_latest.json` (134 ms) measures **software compute throughput on synthetic data**, not human decoding accuracy. This lab is therefore an **automated neuro-signal benchmarking, phantom-testing, and prospective IRB-governed clinical-validation facility**—combining robotic EEG/phantom testing rigs with a strict clinician-in-the-loop software validation harness.

> [!CAUTION]
> Any human EEG, fMRI, or psychometric data collection requires **IRB approval**, written informed consent, HIPAA-compliant data storage, and a licensed clinical psychologist/psychiatrist overseeing mental-health validation. Autonomous psychiatric diagnosis is **permanently prohibited** by both FDA CDS criteria and DUVAST governance.

---

## 1. Pre-registered research questions & kill criteria

| ID | Question | Hypothesis | Kill criterion (pre-registered) |
|:--|:--|:--|:--|
| RQ-BCI-1 | On public, real human fMRI datasets (e.g., NSD / Narratives), does DAXDA's CKA/Procrustes latent-alignment pipeline match or exceed published linear ridge-regression baselines on held-out subjects/runs? | BCI-03 (real-data benchmark) | Held-out Pearson $r$ or top-1 retrieval accuracy lower than ridge baseline, or data leakage detected between train/test folds |
| RQ-BCI-2 | On a calibrated realistic head phantom with embedded dipole sources, what is the true spatial localization error and SNR floor of a 64-channel dry/wet EEG array under robotic motion artefacts? | BCI-04 / BCI-C1 boundary | Documents empirical localization error (expected ~1–3 cm); rejects any single-neuron claim |
| RQ-BCI-3 | In an IRB-approved retrospective/prospective evaluation with licensed clinicians, does DAXDA's mental-health decision-support prototype improve differential-screening flagging (e.g., hidden bipolar II / medical mimics) without increasing false reassurance? | BCI-01 | Sensitivity < 0.90 for high-risk flags, or clinician agreement $\kappa < 0.70$, or any unflagged crisis case → immediate `BLOCK` |

---

## 2. Facility layout

```mermaid
flowchart LR
    A["Zone A: Shielded Neuro-Phantom & EEG Rig (head phantom, dipole driver, robotic actuator)"] --> B["Zone B: Automated Acquisition & Synchronization (64-ch EEG, LSL, hardware trigger)"]
    C["Zone C: IRB Human Study & Clinician Review Room (consent, quiet booth, licensed clinician terminal)"] --> B
    B --> D["Zone D: HIPAA-Compliant Compute & Benchmark Cluster (locked fMRI/EEG/CDS pipelines)"]
    D --> E["Zone E: Audit & Governance Node (DUVAST-LAB + NicoleProtocolGate)"]
```

---

## 3. Equipment list (classes & rough cost bands; pending vendor quotes)

| # | Equipment class | Purpose | Spec target | Est. cost band |
|:-:|:--|:--|:--|:--|
| 1 | Conductive realistic head phantom with embedded programmable dipoles | Ground-truth EEG/MEG localization & volume-conduction testing | 3-shell skull/scalp conductivity match | \$10k–\$30k |
| 2 | 6-DOF robotic phantom/sensor positioning stage | Automated, repeatable electrode-placement & motion-artefact sweeps | ≤ 0.1 mm repeatability, low-EMI motors | \$25k–\$60k |
| 3 | Research-grade 64-channel EEG amplifier + active electrodes | Phantom & IRB-approved human validation | 24-bit, ≥ 1 kHz sampling, LSL/hardware sync | \$25k–\$70k |
| 4 | Hardware stimulus & photodiode/trigger sync unit | Sub-millisecond alignment between stimulus and EEG/fMRI | < 0.5 ms jitter | \$3k–\$10k |
| 5 | RF/acoustic-shielded testing booth | Repeatable low-noise EEG & phantom measurements | ≥ 40 dB acoustic + RF shielding | \$25k–\$60k |
| 6 | Academic 3T MRI scanner access (partner core, not purchased) | Real human fMRI validation (RQ-BCI-1 follow-up) | Pay-per-hour university core | \$600–\$1,000/hr |
| 7 | HIPAA-compliant GPU/CPU compute + WORM archive (DUVAST-LAB) | Locked benchmark containers, de-identified storage, receipts | Encrypted at rest, access-logged, UPS | \$30k–\$80k |
| 8 | Clinician-in-the-loop review workstation | Blinded clinician adjudication of CDS prototype outputs (RQ-BCI-3) | Audit-logged electronic sign-off | \$5k–\$10k |

> [!NOTE]
> No invasive surgical BCI hardware is purchased. Surgical BCI work belongs in hospital neurosurgery IDE programs; this lab validates non-invasive algorithms, phantom physics, and clinician-assisted software.

---

## 4. Workflow scheduling & controls

```mermaid
sequenceDiagram
    participant PI as Clinical/Neuro PI
    participant LIMS as Study Registry / IRB Lock
    participant SCH as Benchmark & Rig Scheduler
    participant RIG as Robotic Phantom / EEG
    participant CLN as Licensed Clinician Panel
    participant DV as DUVAST-LAB
    PI->>LIMS: Register dataset split, metric, safety floor + IRB ID
    LIMS->>DV: Lock pre-registration & train/test split hashes
    SCH->>RIG: Run automated phantom dipole & motion sweeps
    RIG->>DV: Raw BIDS-formatted EEG/trigger files hashed at acquisition
    SCH->>CLN: Present blinded CDS screening cases (with VRIN/F/K validity gates)
    CLN->>DV: Signed clinician adjudications
    DV->>PI: Pre-render accuracy/sensitivity/kappa receipt -> PI sign-off -> RELEASE / BLOCK
```

- **Leakage prevention:** train/test splits for fMRI/EEG decoding are locked by hash before any model fitting; synthetic throughput benchmarks are tagged `SW` (software speed) and forbidden from clinical claims.
- **Hard clinical safety gate (RQ-BCI-3):** any missed acute crisis flag triggers an automatic `F024` `BLOCK` and mandatory CAPA before further testing.
- **Data format:** all neurophysiology data stored in **BIDS (Brain Imaging Data Structure)** for independent external reproducibility.

---

## 5. Data capture, audit trail & DUVAST-LAB integration

- **Captured raw streams (WORM ≥ 10 yr; HIPAA-segregated for human data):** BIDS-formatted raw EEG/fMRI files, hardware trigger logs, phantom dipole ground-truth waveforms, de-identified psychometric item responses, blinded clinician adjudications, locked container digests.
- **Audit trail:** hash-chained `lab_events.jsonl` + HIPAA access logs + clinician electronic signatures.
- **DUVAST-LAB hooks:** reuses DUVAST-01 state machine, CAT-13 pre-render receipts, CAT-15/19/20; enforces **CAT-21** (evidence tier—separates `SW` compute benchmarks from `T5` clinical accuracy), **CAT-22** (electrode impedance & trigger-jitter calibration), **CAT-23** (train/test split & endpoint pre-registration), **CAT-24** (zero missed crisis flags + baseline ridge comparison), **CAT-25** (BIDS raw-data hash linkage), and **CAT-26** (multi-subject / multi-clinician inter-rater reliability).

---

## 6. Phased roadmap

| Phase | Est. duration | Deliverable | Exit gate |
|:--|:--|:--|:--|
| 0 | 1–3 mo | Neuro/clinical PI, IRB protocol submitted, HIPAA infra & DUVAST-LAB CAT-21..26 coded | IRB & HIPAA sign-off |
| 1 | 3–6 mo | RQ-BCI-1 real human public fMRI benchmark (NSD/Narratives) | Beats or matches ridge baseline with zero leakage |
| 2 | 6–9 mo | RQ-BCI-2 robotic head-phantom EEG localization & artefact map | Empirical spatial/SNR curve published |
| 3 | 9–15 mo | RQ-BCI-3 IRB-approved clinician-in-the-loop CDS validation | Sensitivity ≥ 0.90, $\kappa \ge 0.70$, zero missed crisis flags |
