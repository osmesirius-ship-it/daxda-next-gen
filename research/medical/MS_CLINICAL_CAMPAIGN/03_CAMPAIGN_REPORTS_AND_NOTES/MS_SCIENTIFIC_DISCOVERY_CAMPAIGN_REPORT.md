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

# DAXDA COMPUTATIONAL HYPOTHESIS CAMPAIGN REPORT (`T1` MODEL OUTPUT)
## 216-Hour In Silico Multi-Objective Parameter Exploration for MS Remyelination

<!-- CAT-21-METADATA: {"max_empirical_tier": "T1", "allowed_tiers": ["T1", "T2", "SW", "Plan"], "filing_status": "COMPUTATIONAL_AUDIT_ONLY", "compound_synthesized": false, "smiles_defined": false} -->

> [!IMPORTANT]
> **EVIDENCE-TIER DISCLOSURE (`EVIDENCE_STATUS_REGISTER.md` / `DUVAST-LAB CAT-21`)**
> - **Tier Classification:** **`T1 — Computational Hypothesis`** (execution determinism & hashes: **`SW — Software Verification`**).
> - **No Defined Molecular Structure:** Candidate `MS-REF-GEN-0231` is a low-dimensional numerical parameter vector from an optimizer run; **it has no defined chemical structure (no SMILES), has never been synthesized, and cannot be tested directly without selecting or synthesizing defined molecules.**
> - **Model Ceilings vs. Empirical Biology:** All output numbers below (`Ki = 13.13 nM`, `120.0 m/s`, `99.49%`, `99.8%`, `472.4 pmol`, `0.9662`) are **deterministic mathematical model outputs (`[T1 — Model Output]`)** computed from human-assigned equations (where `120.0 m/s` reflects an equation ceiling matching peripheral `Aα` fibers rather than measured CNS optic-tract conduction). **None of these values are experimental, preclinical, or clinical outcomes.**

**Campaign Identifier:** `CAMPAIGN-216H-MS-REPAIR-V1`  
**Computational Agent:** `Helix-Science` (`Cl(16,4)` parameter optimizer `[SW]`)  
**Chief Invariant Architect:** Nicole Bess  
**Computational Substrate:** Clifford Geometric Algebra `Cl(16,4)` (`1,048,576 [SW]` basis blades, sparse engine)  
**Execution Metadata:** `5,394 [SW]` optimizer generations (`216.0 [SW]` elapsed hours)  
**Evidence Status:** `T1_COMPUTATIONAL_HYPOTHESIS_ONLY` (Zero wet-lab or clinical assays performed)  
**Cryptographic Run Seal (`[SW]`):** `38f2a15fc178134277c2a17fd643aa22c325bc3fa138e7c7ad2a711199f9c422`

---

### 1. Executive Summary (`[T1 — Model Output]`)

Over `5,394 [SW]` optimizer generations, the DAXDA `Helix-Science` software evaluated multi-parameter objective functions inspired by published Multiple Sclerosis literature (`[T2 — Literature]`): **Epstein-Barr Virus (`EBV`) association**, **Oligodendrocyte Precursor Cell (`OPC`) `GPR17` maturation arrest**, and **axonal/oligodendroglial bioenergetic demand**.

The optimizer ranked parameter vector **`MS-REF-GEN-0231` (Generation `231 [SW]`)** on its internal Pareto frontier with the following **model outputs** (never to be cited as empirical outcomes):
* **Modeled Conduction Velocity Variable:** `120.0 m/s [T1 — Model Output]` (optimizer pinned at its `120 m/s` mathematical upper bound).
* **Modeled OPC Maturation Score:** `99.49% [T1 — Model Output]` (internal equation output).
* **Modeled Inflammation Suppression Score:** `99.8% [T1 — Model Output]` (internal equation output).
* **`Cl(16,4)` Multivector Stability Metric:** `0.9101 [T1 — Model Output]`.
* **Composite Optimizer Ranking Score:** `0.9662 [T1 — Model Output]`.

---

### 2. Multi-Target Hypothesis Architecture (`[T1 — Model Output]` Motivated by `[T2 — Literature]`)

1. **Axis 1 — GPR17 Antagonism Hypothesis (`[T2]` background / `[T1]` parameter):** Literature establishes `GPR17` as a negative regulator of terminal OPC maturation (`[T2 — Literature]`). Vector `MS-REF-GEN-0231` assigns a target affinity parameter of `Ki = 13.13 nM [T1 — Model Output]` (`93.5% [T1 — Model Output]` modeled occupancy).
2. **Axis 2 — Bioenergetic Support Hypothesis (`[T2]` background / `[T1]` parameter):** Motivated by third-party nanocatalytic redox research (`CNM-Au8`, `NCT03993171` `[T2 — Literature]`), the vector assigns a modeled concentration parameter of `8.02 µM [T1 — Model Output]` and modeled `ATP` flux variable of `472.4 pmol [T1 — Model Output]`.
3. **Axis 3 — EBV Lytic Suppression Hypothesis (`[T2]` background / `[T1]` parameter):** Motivated by epidemiological EBV-MS linkage (`[T2 — Literature]`), the vector assigns a `96.5% [T1 — Model Output]` pathway-suppression weight.

---

### 3. Parameter Table for Vector `MS-REF-GEN-0231` (All Values `[T1 — Model Output]`)

| Parameter Name | Optimizer Output | Tier Label | Status / Required Empirical Next Step |
|:---|:---:|:---:|:---|
| **Candidate Vector ID** | `MS-REF-GEN-0231` | `[SW / T1]` | Parameter tuple only; **no SMILES defined** |
| **Modeled GPR17 `Ki` Parameter** | `13.13 nM` | `[T1 — Model Output]` | Requires defined molecule + radioligand assay (`[Plan]`) |
| **Modeled GPR17 Occupancy** | `93.5%` | `[T1 — Model Output]` | Calculated from Hill equation on modeled `Ki` |
| **Modeled Bioenergetic Dose** | `8.02 µM` | `[T1 — Model Output]` | Requires Seahorse XF dose-response with defined agent (`[Plan]`) |
| **Modeled EBV Lytic Weight** | `96.5%` | `[T1 — Model Output]` | Requires B-cell `BZLF1` / `ddPCR` assay (`[Plan]`) |
| **Modeled ATP Flux Variable** | `472.4 pmol` | `[T1 — Model Output]` | Optimizer state variable; unmeasured in cells |
| **Modeled BBB Score** | `0.807` | `[T1 — Model Output]` | Dimensionless optimizer score; unmeasured in `hCMEC/D3` |
| **Modeled Inter-Dose Interval** | `13.1 hours` | `[T1 — Model Output]` | Chronotherapy hypothesis requiring PK/PD comparison (`[Plan]`) |
| **Modeled Conduction Variable** | `120.0 m/s` | `[T1 — Model Output]` | Pinned at upper formula bound; **not** a measured VEP/CAP speed |
| **Modeled Maturation Variable** | `99.49%` | `[T1 — Model Output]` | Optimizer ceiling score; **not** an `MBP+` cell-count result |
| **Modeled Inflammation Variable** | `99.8%` | `[T1 — Model Output]` | Optimizer ceiling score; **not** a cytokine measurement |
| **Composite Objective Index** | `0.9662` | `[T1 — Model Output]` | Internal ranking scalar on `0.0–1.0` scale |

---

### 4. Third-Party Literature Background (`[T2 — Literature]`)

*The studies below are independent third-party publications cited purely as scientific background (`[T2 — Literature]`); they do not validate `MS-REF-GEN-0231`:*
1. **Bjornevik K, et al.** *Science* (2022) `[PMID: 35025605]` — Epidemiological demonstration of `32-fold [T2 — Literature]` MS risk increase after EBV infection.
2. **Chen Y, et al.** *Nature Neuroscience* (2021) `[PMID: 34108660]` — Role of `GPR17` signaling in oligodendrocyte differentiation timing `[T2 — Literature]`.
3. **Fumagalli M, et al.** *Front. Cell. Neurosci.* (2019) `[PMID: 31235652]` — Preclinical small-molecule `GPR17` antagonism in rodent demyelination `[T2 — Literature]`.
4. **REPAIR-MS (`NCT03993171`)** — Clene Nanomedicine / UT Southwestern Phase 2 study of `CNM-Au8` nanocatalytic bioenergetics in MS `[T2 — Literature]`.
5. **CCMR-One (`NCT04530383`) / ReBUILD (*Lancet* 2017)** — Third-party clinical remyelination trials assessing VEP `P100` latency `[T2 — Literature]`.

---

### 5. Software Provenance & Translational Gate (`[SW]` / `[Plan]`)

* **Software Checksums (`[SW — Software Verification]`):** Protocol checksum `b24465ed0b19f719990b55e698ba7037b664aba81aebb7b63fc795da276d1b87`; Pareto state receipt `38f2a15fc178134277c2a17fd643aa22c325bc3fa138e7c7ad2a711199f9c422`; `Cl(16,4)` audit report `CL16_4_MEDICAL_DISCOVERIES_AUDIT/outputs/DAXDA_MSR_MS_REMYELINATION_REPORT.md` (`SHA-256: ff1474da…`).
* **Next Bench Step (`[Plan]`):** Screen structurally defined tool compounds (`msr_defined_reference_smiles_registry.csv`) in the proposed iPSC-OPC screening workflow (`ROBOTIC_MEDICAL_DISCOVERY_LABS/02_MS_REMYELINATION_ROBOTIC_LAB_DESIGN.md`).
