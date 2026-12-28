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

# DAXDA Multiple Sclerosis Remyelination Robotic Lab — Design Document (v0.1, DRAFT)

**Status:** Design proposal. Nothing in this document has been built, purchased, or validated.  
**Scope driver:** [DAXDA_MSR_MS_REMYELINATION_REPORT.md](../CL16_4_MEDICAL_DISCOVERIES_AUDIT/outputs/DAXDA_MSR_MS_REMYELINATION_REPORT.md) (`DAXDA-MSR`, SHA-256 `ff1474da…`)  
**Verification backbone:** [DUVAST-01](../../../DUVAST_01/README.md)

> [!IMPORTANT]
> The `DAXDA-MSR` audit confirmed that candidate `MS-REF-GEN-0231` has **no defined chemical structure (SMILES)** and **no wet-lab data**, so it cannot be synthesized or entered into clinical/FDA filings. This robotic lab is designed to test the underlying **multi-target remyelination hypothesis** honestly at the bench using **defined, commercially available reference compounds** (published GPR17 antagonists such as HAMI 3379 / pranlukast, clemastine fumarate positive control, bioenergetic agents, and EBV lytic-cycle inhibitors) in primary/iPSC-derived human oligodendrocyte precursor cell (OPC) differentiation and myelination assays.

> [!CAUTION]
> Primary/iPSC human cells and any EBV-positive B-cell co-cultures require BSL-2 containment and institutional biosafety approval. Any subsequent rodent cuprizone/EAE study must be outsourced to an AAALAC-accredited CRO under IACUC oversight. No FDA IND or human clinical work is permitted until defined molecules pass GLP safety pharmacology and toxicology.

---

## 1. Pre-registered research questions & kill criteria

| ID | Question | Hypothesis | Kill criterion (pre-registered) |
|:--|:--|:--|:--|
| RQ-MSR-1 | Does our automated human iPSC-OPC assay reproduce clemastine fumarate's published increase in MBP+ mature oligodendrocytes? | MSR-01 (assay calibration) | Z'-factor < 0.5 or fails to show ≥ 1.5× MBP+ increase over DMSO vehicle → re-optimize assay before screening |
| RQ-MSR-2 | Do defined GPR17 antagonists (HAMI 3379, pranlukast, montelukast) outperform clemastine in MBP+ maturation yield without cytotoxicity? | MSR-03 | EC50 > 10 µM or therapeutic window (CC50/EC50) < 10 |
| RQ-MSR-3 | Does adding mitochondrial bioenergetic support (NAD+ precursor / nanocatalytic control) produce true Bliss synergy with GPR17 blockade on MBP+ wrapping of nanofiber scaffolds? | MSR-05 (pair) | Bliss synergy excess < 10% across 6×6 concentration matrix ($n \ge 3$ independent differentiations) |
| RQ-MSR-4 | In an OPC + EBV-infected B-cell conditioned-media stress assay, do defined EBV lytic inhibitors preserve OPC maturation? | MSR-04 / MSR-05 | No statistically significant rescue of MBP+ area vs. DMSO control ($\alpha = 0.05$) |

---

## 2. Facility layout

```mermaid
flowchart LR
    A["Zone A: BSL-2 iPSC-OPC & EBV-B Cell Culture (separate biosafety cabinets)"] --> B["Zone B: Compound Management & Acoustic Dispensing (Echo/liquid handler)"]
    B --> C["Zone C: Automated Incubation & Media Exchange (robot arm, hotel, incubator)"]
    C --> D["Zone D: High-Content Imaging (MBP/O4/DAPI) & Bioenergetics (ATP/Seahorse)"]
    D --> E["Zone E: Data & Audit (LIMS, cheminformatics SMILES registry, DUVAST-LAB)"]
```

---

## 3. Equipment list (classes & rough cost bands; pending vendor quotes)

| # | Equipment class | Purpose | Spec target | Est. cost band |
|:-:|:--|:--|:--|:--|
| 1 | Acoustic or low-volume nanoliter liquid dispenser | 6×6 drug-combination dose-response matrices with < 0.1% DMSO | 2.5 nL–5 µL, 96/384-well | \$120k–\$280k |
| 2 | Automated liquid handler + plate washer | iPSC-OPC seeding, gentle media swaps, fixation & immunostaining | 96-head + 8-channel, HEPA hood | \$80k–\$250k |
| 3 | Collaborative robot arm + automated CO₂ incubator + hotel | 7–14 day unattended differentiation & imaging schedules | SBS gripper, ±0.1 °C, 5% CO₂ | \$90k–\$190k |
| 4 | High-content confocal imager | Quantify O4+, MBP+ area, myelin-sheath wrapping on aligned nanofibers | 20×/40× water objective, 4-laser | \$200k–\$450k |
| 5 | Extracellular flux & ATP luminescence reader | Measure mitochondrial OCR/ATP flux directly (replaces simulated 472 pmol) | 96-well Seahorse + multimode reader | \$90k–\$220k |
| 6 | Automated cell counter + mycoplasma PCR cycler | Batch QC for every iPSC-OPC lot | Routine lot release | \$15k–\$35k |
| 7 | Two Class II Biosafety Cabinets | Strict physical separation of OPC cultures and EBV-B cell lines | Certified annually | \$20k–\$40k |
| 8 | Compute & WORM audit node (DUVAST-LAB) | LIMS, mandatory SMILES/InChIKey registry, receipts, WORM store | UPS, immutable archive | \$15k–\$40k |

---

## 4. Workflow scheduling & controls

```mermaid
sequenceDiagram
    participant PI as PI (human)
    participant LIMS as LIMS + SMILES Registry
    participant SCH as Scheduler
    participant DISP as Liquid Dispenser
    participant INC as Automated Incubator
    participant IMG as Confocal Imager
    participant DV as DUVAST-LAB
    PI->>LIMS: Register RQ + SMILES/InChIKey + vendor CoA + kill criterion
    LIMS->>DV: Lock protocol hash (blocks any compound lacking SMILES)
    SCH->>DISP: Seed iPSC-OPCs on nanofiber 96/384-well plates + blind drug matrix
    SCH->>INC: 7-day differentiation with scheduled media/compound refresh
    SCH->>DISP: Automated fix + O4/MBP/DAPI stain + parallel ATP plate
    SCH->>IMG: Acquire full-well z-stacks (blinded barcodes)
    IMG->>DV: Hash raw OME-TIFF + plate-reader files at acquisition
    DV->>PI: Pre-render Z', EC50, Bliss receipt -> PI review -> RELEASE / BLOCK
```

- **Mandatory chemical identity gate:** No compound may enter a protocol without a verified **SMILES**, **InChIKey**, batch number, and vendor Certificate of Analysis (LC-MS purity ≥ 95%). Undefined identifiers like `MS-REF-GEN-0231` are automatically rejected by the LIMS.
- **Controls on every plate:** DMSO vehicle, clemastine fumarate (1 µM positive remyelination control), staurosporine (cytotoxicity control).
- **Plate QC:** Z'-factor ≥ 0.5 required to accept any screening plate; failed plates are logged and flagged, never silently discarded.

---

## 5. Data capture, audit trail & DUVAST-LAB integration

- **Captured raw streams (WORM ≥ 10 yr):** raw OME-TIFF z-stacks, raw ATP/OCR files, compound SMILES/CoA PDFs, pipetting transfer logs (CSV), cell-lot passage & mycoplasma records, containerized CellProfiler/Python analysis digests.
- **Audit trail:** hash-chained `lab_events.jsonl` + electronic signatures (21 CFR Part 11-ready design).
- **DUVAST-LAB hooks:** reuses DUVAST-01 state machine, CAT-13 pre-render receipts (blocks text from claiming "120 m/s" or "99.49%" when raw data shows otherwise), CAT-15/19/20; enforces **CAT-21** (evidence tier), **CAT-22** (imager/pipette calibration), **CAT-23** (pre-registration), **CAT-24** (Z' & control gate), **CAT-25** (SMILES + raw-data hash linkage), and **CAT-26** (≥ 3 independent differentiation lots).

---

## 6. Phased roadmap

| Phase | Est. duration | Deliverable | Exit gate |
|:--|:--|:--|:--|
| 0 | 1–3 mo | Neurobiology PI hired/partnered, BSL-2 approval, DUVAST-LAB CAT-21..26 coded | Approvals + SMILES gate active |
| 1 | 3–6 mo | RQ-MSR-1 clemastine calibration in human iPSC-OPCs | Z' ≥ 0.5 across 3 lots |
| 2 | 6–12 mo | RQ-MSR-2/3 GPR17 + bioenergetic matrix screen | Replicated Bliss synergy ≥ 10% or kill |
| 3 | 12–18 mo | RQ-MSR-4 EBV stress co-culture; if positive, medicinal chemistry & CRO cuprizone mouse study | Defined lead SMILES + CRO IACUC protocol |
