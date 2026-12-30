<!--
Copyright 2024-2026 Nicole Bess
SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial

Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
OR a separately executed formal Commercial License Contract with Nicole Bess.
See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.
-->

# DAXDA Acoustic Oncology Robotic Lab — Design Document (v0.1, DRAFT)

**Status:** Design proposal. Nothing in this document has been built, purchased, or validated.
**Scope driver:** [CL16_4_PHONON_LASER_ONCOLOGY_REPORT.md](../CL16_4_PHONON_LASER_ONCOLOGY_AUDIT/outputs/CL16_4_PHONON_LASER_ONCOLOGY_REPORT.md) (DAXDA-PLO, SHA-256 `387896df…`)
**Verification backbone:** [DUVAST-01](../../../DUVAST_01/README.md)

> [!IMPORTANT]
> The DAXDA-PLO campaign found that a phonon laser (SASER) **cannot** reach tumours in the body: penetration depth is about 20 µm at 1 GHz and below 1 nm at the 441 GHz superlattice SASER frequency. This lab is therefore designed to **test acoustic oncology hypotheses honestly at the bench**: in tissue-mimicking phantoms and in cultured cells/spheroids. It covers coherent MHz phased arrays (PLO-07), low-intensity selective ablation (PLO-04), and the micron-depth GHz cell experiment (PLO-06). It is not a patient-treatment facility.

> [!CAUTION]
> Cell work requires an institutional biosafety approval (BSL-1/BSL-2 depending on cell lines). Any animal work must go through a partner institution's IACUC. Any human use requires an FDA IDE/IND and IRB approval. None of these approvals exist today. A qualified PI (acoustics/biomedical engineering) and a biosafety officer must own the lab.

---

## 1. Research questions the lab must answer

| ID | Question | Hypothesis tested | Kill criterion (pre-registered) |
|:--|:--|:--|:--|
| RQ-1 | Does array phase control (aberration correction) shrink focal volume and raise peak pressure through a skull/rib phantom vs. uncorrected focusing? | PLO-07 | No statistically significant improvement in focal −6 dB volume (n ≥ 10 placements, α = 0.05) |
| RQ-2 | Do low-intensity pulsed ultrasound parameters kill cancer cell lines selectively over matched non-malignant lines? | PLO-04 | Selectivity ratio (IC50 healthy / IC50 cancer) < 2 across ≥ 3 cell-line pairs, or failure to replicate on a second day/operator |
| RQ-3 | Can a GHz acoustic source affect a cell monolayer at all, and does any effect come from heating rather than coherence? | PLO-06 | No effect beyond a temperature-matched thermal control |
| RQ-4 | Do CEM43 dose predictions match measured lesion size in phantoms? | PLO-01 baseline (calibration) | Lesion-size prediction error > 20 % → recalibrate before RQ-1–3 |

Every RQ is registered in the lab system with its kill criterion **before** the first run (see §5 hypothesis locking).

---

## 2. Facility layout

```mermaid
flowchart LR
    A["Zone A: Cell culture (BSL-2 cabinet, incubators)"] --> B["Zone B: Automation cell (liquid handler, plate hotel, robot arm)"]
    B --> C["Zone C: Acoustic exposure bay (degassed water tank, transducers, hydrophone, 3-axis stage)"]
    C --> B
    B --> D["Zone D: Readout (plate reader, high-content imager)"]
    D --> E["Zone E: Data & control (scheduler, LIMS, DUVAST-LAB node)"]
    C --> E
```

## 3. Equipment list (equipment classes; vendors are examples only, pending quotes)

| # | Equipment class | Purpose | Example class / spec target | Est. cost band |
|:-:|:--|:--|:--|:--|
| 1 | Research ultrasound platform, programmable multi-channel | Drive phased arrays with per-element phase/amplitude control | 128–256 channels, arbitrary waveform, open API (e.g. Verasonics Vantage class) | \$150k–\$300k |
| 2 | Focused & phased-array transducers | Exposures 0.5–3 MHz; one high-frequency (20–50 MHz) element | Single-element focused + 128-element array | \$20k–\$80k |
| 3 | Calibrated hydrophones (needle + fibre-optic) | Absolute pressure field mapping; traceable calibration | NIST/NPL-traceable calibration certificate | \$15k–\$40k |
| 4 | Degassed water tank + 3-axis motorized positioner | Field scans, sample positioning | ≤ 10 µm repeatability, dissolved O₂ monitoring | \$25k–\$60k |
| 5 | Fibre-optic thermometry (multi-channel) | Temperature at focus without ultrasound artefact | ±0.2 °C, ≥ 4 channels | \$10k–\$25k |
| 6 | Tissue-mimicking phantom prep station | Agar/gel phantoms with known attenuation; skull/rib aberrators | Attenuation verified per batch | \$5k–\$15k |
| 7 | Acoustically transparent sample holders | Culture plates/chambers for exposure | Mylar/PET-film-bottom plates, standing-wave mitigation | \$2k–\$10k |
| 8 | Liquid-handling robot | Seeding, dosing, staining, wash steps | 8-channel + 96-head, deck gripper (e.g. Opentrons Flex / Hamilton class) | \$30k–\$250k |
| 9 | Collaborative robot arm + plate hotel | Move plates incubator ↔ handler ↔ exposure bay ↔ readers | SBS plate gripper, safety-rated | \$40k–\$90k |
| 10 | Automated CO₂ incubator | Culture with robot access | Automation-ready door/transfer | \$40k–\$100k |
| 11 | Multimode plate reader | Viability (ATP luminescence, resazurin), ROS probes | Lum/fluor/abs | \$30k–\$80k |
| 12 | High-content imager | Live/dead, morphology, spheroid size | Confocal-capable preferred | \$150k–\$400k |
| 13 | Biosafety cabinet (Class II) | Manual culture steps | Certified annually | \$10k–\$20k |
| 14 | GHz acoustic source (RQ-3 only) | Thin-film/BAW transducer for monolayer test | Collaboration with a physics lab preferred over purchase | Partnership |
| 15 | Compute & storage node (DUVAST-LAB) | Scheduler, LIMS, receipts, immutable storage | WORM object storage, UPS | \$15k–\$40k |

> [!NOTE]
> A phonon-laser (SASER) source is **deliberately not purchased**. Per DAXDA-PLO it cannot test a therapeutic question. RQ-3 uses a conventional GHz thin-film transducer, which answers the same in-vitro physics question.

---

## 4. Workflow scheduling

### 4.1 Standard experiment run (RQ-2 example)

```mermaid
sequenceDiagram
    participant PI as PI (human)
    participant LIMS as LIMS / Hypothesis Lock
    participant SCH as Scheduler
    participant LH as Liquid handler
    participant ARM as Robot arm
    participant US as Acoustic bay
    participant RD as Readers
    participant DV as DUVAST-LAB
    PI->>LIMS: Register protocol + kill criterion
    LIMS->>DV: Lock hash (pre-registration receipt)
    SCH->>DV: Pre-flight checks (calibration valid? tank O2? temps?)
    DV-->>SCH: GO / BLOCK
    SCH->>LH: Seed plates (randomized layout, blinded IDs)
    SCH->>ARM: Plate to incubator (24 h)
    SCH->>ARM: Plate to acoustic bay
    US->>DV: Waveform + hydrophone + temperature logs (signed)
    SCH->>ARM: Return plate, incubate 24/48/72 h
    SCH->>RD: Viability + imaging readout
    RD->>DV: Raw files hashed at acquisition
    DV->>PI: Analysis receipt (pre-render) -> human review -> release or block
```

### 4.2 Scheduling rules

| Rule | Detail |
|:--|:--|
| Resource model | Each instrument is a single-occupancy resource; the scheduler solves a constrained job-shop problem (plates = jobs, instruments = machines, incubation = timed waits) |
| Hard time windows | Exposure must start within ±15 min of the planned post-seeding time; readouts within ±30 min of the planned time point, otherwise the plate is flagged `PROTOCOL_DEVIATION` |
| Calibration gating | Hydrophone calibration ≤ 12 months; daily field-scan check of focus position (±0.5 mm) and peak pressure (±10 %) before any exposure block |
| Randomization | Plate layouts and exposure order randomized per run by a seeded RNG; the seed is recorded in the receipt |
| Blinding | Readers and analysts see coded plate IDs only; unblinding happens after analysis lock |
| Controls on every plate | Sham exposure (transducer off, same handling), thermal-matched control (water-bath heating to measured peak temperature), untreated, positive kill control |
| Replication | ≥ 3 biological replicates on ≥ 2 separate days; ≥ 1 replicate by a second operator |
| Failure handling | Any DUVAST-LAB `BLOCK` pauses the queue; plates in progress are finished and marked, never silently re-run |

---

## 5. Data capture

| Stream | Captured data | Format | Hashed at |
|:--|:--|:--|:--|
| Protocol & hypothesis | RQ, parameters, kill criterion, analysis plan | JSON (schema-validated) | Registration (before first run) |
| Acoustic exposure | Per-element phases/amplitudes, waveform, PRF, duty cycle, duration | HDF5 + JSON sidecar | End of each exposure |
| Field verification | Hydrophone 3D scan, peak pressures, MI, I_SPTA | HDF5 | Daily check |
| Thermometry | Fibre-optic temperature traces, computed CEM43 | CSV/HDF5 | End of exposure |
| Environment | Tank temperature, dissolved O₂, incubator CO₂/temp | Time series | Continuous, hourly chunks |
| Biology readouts | Raw plate-reader files, raw images (not just summaries) | Vendor raw + OME-TIFF | Acquisition |
| Sample lineage | Cell line ID, passage, STR authentication, mycoplasma status | LIMS records | Each event |
| Analysis | Code commit hash, container digest, outputs | Git + OCI digest | Analysis run |

Principles: raw data is never overwritten; derived data always links to the hashes of its inputs; time sync uses NTP/PTP across all instruments.

---

## 6. Audit trail

- **Append-only event log** (`lab_events.jsonl`): every scheduler action, instrument command, deviation, and human sign-off, each entry chaining the SHA-256 of the previous entry (hash chain).
- **WORM storage** for raw data with retention ≥ 10 years.
- **Electronic signatures** for protocol approval, unblinding, and release: named individual, meaning of signature, timestamp. This is designed to support **21 CFR Part 11** / GLP readiness later, but this lab is not GLP-certified.
- **Deviation and CAPA records** linked to affected runs.
- **Periodic independent re-computation**: a second analyst rebuilds headline numbers from raw files using the locked analysis container.

---

## 7. DUVAST integration (DUVAST-LAB extension)

DUVAST-01 already provides a session state machine, pre-render signed receipts, an invariant override table (F001–F020), evidence hashing, and a human release signatory (CAT-20). The lab reuses these and adds wet-lab categories.

### 7.1 Mapping existing DUVAST mechanisms

| DUVAST-01 mechanism | Lab use |
|:--|:--|
| `state_machine.py` (INITIALIZED → ACTIVE → … → RELEASED/BLOCKED) | One session per experiment campaign; `PAUSED_PENDING_DISPOSITION` on any deviation |
| `receipt.py` pre-render receipts | Analysis numbers are sealed **before** any report/LLM text is generated, which prevents text inflating results (extends CAT-13) |
| `evidence/input_hashes`, `output_hashes` | Raw instrument files and analysis outputs |
| CAT-07 / CAT-15 determinism & reproducibility | Re-run analysis container on raw data, bitwise-identical outputs |
| CAT-19 tamper integrity | Hash-chain verification of `lab_events.jsonl` and WORM objects |
| CAT-20 human release signatory | Named PI sign-off required before any result leaves the lab |

### 7.2 Proposed new categories (to be implemented)

| Category | Checks | Failure code → effect |
|:--|:--|:--|
| CAT-21 Evidence-tier integrity | No claim may be labelled above its evidence tier (see register). E.g. a `COMPUTATIONAL` result cannot appear in output text as "confirmed" or "proven" | F021 → `BLOCK` release |
| CAT-22 Calibration validity | Hydrophone/thermometry calibration in date; daily field check passed | F022 → `BLOCK` exposure |
| CAT-23 Pre-registration lock | Analysis plan hash registered before first data; outcome matches registered endpoint | F023 → `BLOCK` (result reported only as exploratory) |
| CAT-24 Control completeness | Sham, thermal-matched, and positive controls present and within acceptance ranges | F024 → `BLOCK` |
| CAT-25 Raw-data linkage | Every reported number traces to hashed raw files | F025 → `BLOCK` |
| CAT-26 Replication | Biological/day/operator replication thresholds met | F026 → downgrade to `PRELIMINARY` |

### 7.3 Example lab receipt (schema sketch)

```json
{
  "receipt_type": "DUVAST-LAB-ANALYSIS",
  "rq_id": "RQ-2",
  "hypothesis_id": "PLO-04",
  "preregistration_sha256": "<hash>",
  "raw_input_sha256": ["<plate_reader_raw>", "<images_manifest>"],
  "analysis_container_digest": "sha256:<oci>",
  "git_commit": "<commit>",
  "results": {"selectivity_ratio": null, "ci95": null, "n_bio_reps": null},
  "evidence_tier_after_run": "IN_VITRO_PRELIMINARY",
  "categories": {"CAT-21": "PASS", "CAT-22": "PASS", "CAT-23": "PASS", "CAT-24": "PASS", "CAT-25": "PASS", "CAT-26": "PASS"},
  "release_signatory": null,
  "state": "PAUSED_PENDING_DISPOSITION"
}
```

---

## 8. Phased roadmap

| Phase | Duration (est.) | Deliverable | Exit gate |
|:--|:--|:--|:--|
| 0 | 1–3 months | PI hired/partnered, biosafety approval, quotes, DUVAST-LAB CAT-21…26 coded and unit-tested | Approvals in hand |
| 1 | 3–6 months | Acoustic bay + phantoms; RQ-4 calibration passes | CEM43 prediction error ≤ 20 % |
| 2 | 6–12 months | RQ-1 (phased-array aberration correction) in phantoms | Pre-registered endpoint met or cleanly killed |
| 3 | 6–12 months (parallel) | Automation cell + RQ-2 cell-line selectivity | Replicated result or clean negative |
| 4 | Optional | RQ-3 via physics-lab collaboration | Thermal-matched control resolved |

Negative results are publishable outcomes and must be reported in grants/investor updates with equal prominence.
