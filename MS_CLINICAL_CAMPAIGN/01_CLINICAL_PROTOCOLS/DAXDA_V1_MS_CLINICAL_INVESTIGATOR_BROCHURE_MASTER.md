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

# INTERNAL COMPUTATIONAL HYPOTHESIS & PLANNED PRECLINICAL/TRANSLATIONAL STUDY SPECIFICATION
## Multi-Target MS Remyelination Concept (`MS-REF-GEN-0231` — Not an Active IND / Not for Clinical Use)

<!-- CAT-21-METADATA: {"max_empirical_tier": "T1", "allowed_tiers": ["T1", "T2", "Plan", "SW"], "filing_status": "UNFILED_INTERNAL_HYPOTHESIS", "compound_synthesized": false, "smiles_defined": false} -->

> [!CAUTION]
> **MANDATORY EVIDENCE-TIER & NONCLINICAL/CLINICAL QUARANTINE (`CAT-21` ENFORCED)**
> 1. **Not an Investigator's Brochure for an Existing Drug:** Candidate `MS-REF-GEN-0231` (`DAX-MS-0231`) is a **`[T1 — Computational Model Output]`** multi-target parameter vector produced by a `Cl(16,4)` numerical optimizer. **It has no defined chemical structure (no SMILES), has never been synthesized, and has zero experimental in vitro, animal, CMC, toxicology, or human clinical data.**
> 2. **Prior Draft Assay Text Withdrawn:** All numerical assay, dissolution, stability, pharmacokinetic, CYP, genotoxicity (Ames/chromosomal aberration/micronucleus), safety pharmacology, animal toxicology, and human VEP/MRI figures that appeared in v1.0 of this document were unperformed conceptual placeholders and have been **withdrawn as empirical claims** and relabeled strictly as **`[Plan — Proposed Future Study / Target Specification]`** or **`[T1 — Model Output]`**.
> 3. **Prohibition on Clinical Use:** No IND (`21 CFR 312`) or IRB approval exists. This document **must never** be distributed to patients, clinicians, funders, or regulators as an actionable treatment protocol or completed Investigator's Brochure.

**Document Tracking:** `DAXDA-MS-0231-HYPOTHESIS-AND-STUDY-PLAN-V2` (Supersedes v1.0 draft)  
**Concept Identifier:** `MS-REF-GEN-0231` (`[T1 — Model Output]` Three-Axis Parameter Vector)  
**Computational Architect:** Nicole Bess (DAXDA AI, LLC)  
**Computational Engine:** DAXDA `Helix-Science` (`Cl(16,4)` sparse multivector engine `[SW]`)  
**Current Development Stage:** Pre-synthesis computational hypothesis (`[T1]`) + Proposed robotic iPSC-OPC screening plan (`ROBOTIC_MEDICAL_DISCOVERY_LABS/02_MS_REMYELINATION_ROBOTIC_LAB_DESIGN.md` `[Plan]`)

---

## 1. DOCUMENT GOVERNANCE & COMPLIANCE BOUNDARIES

* **Evidence Status Register Alignment:** Every quantitative figure in this specification carries an explicit tier tag from `EVIDENCE_STATUS_REGISTER.md`:
  - `[T1 — Model Output]`: Deterministic calculation on human-assigned equations/weights; **not** a biological measurement.
  - `[T2 — Literature]`: Third-party peer-reviewed or ClinicalTrials.gov-registered external finding.
  - `[SW — Software Verification]`: Execution metadata or software self-test metric.
  - `[Plan]`: Proposed future experimental assay, target engineering specification, or prospective trial design parameter (unmeasured today).
* **Mandatory Wet-Lab Entry Gate (`CAT-25` SMILES Gate):** Before any bench assay executes, each test article must have a verified molecular structure (canonical SMILES/InChIKey) or nanomaterial characterization certificate and vendor Certificate of Analysis (CoA), starting with defined reference tool compounds listed in `ROBOTIC_MEDICAL_DISCOVERY_LABS/msr_defined_reference_smiles_registry.csv` (`[Plan]`).

---

## 2. THERAPEUTIC RATIONALE & THIRD-PARTY LITERATURE BACKGROUND (`[T2 — Literature]`)

### 2.1 The Remyelination Deficit in Multiple Sclerosis (`[T2 — Literature]`)
Multiple Sclerosis affects `> 2.8 million [T2 — Literature]` individuals globally. Approved Disease-Modifying Therapies (DMTs) reduce annualized relapse rates (`50–70% [T2 — Literature]`) via peripheral immunomodulation (Lassmann et al., *Nat. Rev. Neurol.* 2012), but `0 [T2 — Literature]` approved therapies reverse chronic CNS demyelination or prevent Progression Independent of Relapse Activity (PIRA). In chronic MS plaques, parenchymal oligodendrocyte precursor cells (OPCs) recruit to lesion margins but experience **differentiation arrest** prior to forming compact `MBP+ / PLP1+` myelin sheaths (Kuhlmann et al., *Brain* 2008 `[T2 — Literature]`).

### 2.2 Third-Party Mechanistic Precedents (`[T2 — Literature]`)
1. **GPR17 Maturation Checkpoint:** Downregulation or pharmacological antagonism of `GPR17` (UniProt `Q13304`) promotes OPC terminal differentiation in preclinical demyelination models (Fumagalli et al., *Front. Cell. Neurosci.* 2019; Chen et al., *Nat. Neurosci.* 2021 `[T2 — Literature]`).
2. **Cellular Bioenergetics (`CNM-Au8` Precedent):** Demyelinated axons and differentiating oligodendrocytes require high `NAD+/NADH` redox and `ATP` capacity; third-party catalytic gold nanocrystals (`CNM-Au8`) have been evaluated in Phase 2 (`NCT03993171`, REPAIR-MS `[T2 — Literature]`).
3. **Epstein-Barr Virus (`EBV`) Risk & Mimicry:** EBV seroconversion confers a `32-fold [T2 — Literature]` increase in MS risk (Bjornevik et al., *Science* 2022), with cross-reactive immunity reported between `EBNA1` and `GlialCAM` (Lanz et al., *Nature* 2022 `[T2 — Literature]`).
4. **Prior Clinical Remyelination Benchmarks:** `Clemastine fumarate` (ReBUILD, Green et al., *Lancet* 2017) shortened VEP `P100` latency by `1.7 ms/eye [T2 — Literature]`; `opicinumab` (RENEW, Cadavid et al., *Lancet Neurol.* 2017) showed `-3.2 ms [T2 — Literature]` per-protocol in acute optic neuritis.

---

## 3. COMPUTATIONAL MULTI-TARGET HYPOTHESIS (`[T1 — Model Output]`)

Across `5,394 [SW — Run Parameter]` optimizer generations (`216.0 hours [SW — Run Parameter]`), the DAXDA `Helix-Science` `Cl(16,4)` optimizer generated candidate parameter vector `MS-REF-GEN-0231`, proposing coordinated modulation across three target axes:

| Hypothesis Axis | Modeled Parameter Value | Evidence Tier | Epistemic Interpretation |
|:--|:--|:--|:--|
| **Axis A: GPR17 Antagonism** | `Ki = 13.13 nM`, `93.5%` occupancy | `[T1 — Model Output]` | Target binding affinity/occupancy objective in optimizer; **not** a measured radioligand `Ki` |
| **Axis B: Bioenergetic Support** | `8.02 µM` dose parameter, `472.4 pmol` ATP parameter | `[T1 — Model Output]` | Modeled metabolic flux variable; **not** a measured Seahorse XF assay result |
| **Axis C: EBV Lytic Suppression** | `96.5%` lytic suppression weight | `[T1 — Model Output]` | Modeled pathway-inhibition weight; **not** a measured qPCR viral-load reduction |
| **Modeled Delivery / Chrono Parameters** | `P_app = 0.807` score, `13.1 h` dosing interval | `[T1 — Model Output]` | Dimensionless permeability score & modeled phase interval; **not** measured `hCMEC/D3` flux |
| **Optimizer Objective Ceilings** | `120.0 m/s` velocity, `99.49%` maturation, `99.8%` inflammation | `[T1 — Model Output]` | Optimizer outputs pinned at upper equation bounds (`120 m/s` is peripheral `Aα` ceiling, not measured CNS conduction) |
| **Composite Objective Score** | `0.9662` (`Cl(16,4)` stability `0.9101`) | `[T1 — Model Output]` | Internal ranking score determined by human-assigned input weights |

---

## 4. PLANNED MEDICINAL CHEMISTRY & CMC WORKSTREAM (`[Plan — Not Yet Executed]`)

*No active pharmaceutical ingredient or nanoparticle formulation for `DAX-MS-0231` exists today. The items below define the planned chemistry and formulation engineering workstream (`[Plan]`):*

1. **Tool-Compound Selection & Medicinal Chemistry (`[Plan]`):**
   - Benchmark published `GPR17` antagonists (`HAMI 3379`, ` Cangrelor` tool controls `[T2]`), defined redox/bioenergetic agents (`nicotinamide riboside`, reference citrate-capped Au nanocatalysts `[T2/Plan]`), and defined nucleoside/kinase EBV lytic inhibitors (`maribavir` / `spironolactone` tool controls `[T2]`) with verified SMILES in `msr_defined_reference_smiles_registry.csv`.
   - Synthesize or source GMP/GLP-grade test articles only after multi-agent synergy is demonstrated in vitro (`[Plan]`).
2. **Target Formulation & Analytical Characterization (`[Plan]`):**
   - Evaluate whether co-formulated enteric multiparticulates (`Eudragit L30 D-55` concept `[Plan]`) or separate oral dosage units provide superior stability and pharmacokinetics.
   - Planned characterization assays: Dynamic Light Scattering (`target Z-average < 100 nm, PDI < 0.15 [Plan]`), zeta potential (`target <= -20 mV [Plan]`), USP Apparatus II two-stage dissolution (`pH 1.2` for `2 h [Plan]` -> `pH 6.8` for `45 min [Plan]`), and ICH Q1A accelerated (`6 mo [Plan]`) / long-term (`24–36 mo [Plan]`) stability.

---

## 5. PLANNED NONCLINICAL PHARMACOLOGY, PK, & GLP TOXICOLOGY (`[Plan — Zero Studies Performed]`)

*All preclinical, pharmacokinetic, metabolic, and toxicological investigations below are **planned studies (`[Plan]`)** required prior to any IND submission:*

| Planned Study Category | Proposed Assay / Design | Target Go/No-Go Gate (`[Plan]`) | Current Status |
|:--|:--|:--|:--|
| **In Vitro Target Engagement** | Human recombinant `GPR17` radioligand / `cAMP` functional assay | Empirical `Ki < 25 nM [Plan]`, `> 500x [Plan]` selectivity vs. `P2Y`/`CysLT` | **Planned** (not run) |
| **In Vitro OPC & Bioenergetics** | Primary rat & human iPSC-OPC `MBP+` imaging + Seahorse XF (`ATP` / `OCR`) | `>= 75% [Plan]` `MBP+` conversion or `p < 0.01 [Plan]` synergy vs. single agents (`Z' >= 0.5 [Plan]`) | **Planned** (not run) |
| **In Vitro EBV Lytic Assay** | `Akata` / `Raji` B-cell `BZLF1` lytic induction & `ddPCR` copy assay | `>= 80% [Plan]` lytic copy suppression at non-cytotoxic concentrations (`CC50/EC50 > 50 [Plan]`) | **Planned** (not run) |
| **Rodent PK & BBB Partitioning** | Sprague-Dawley rat oral/IV PK (`LC-MS/MS` & `ICP-MS`, `0–48 h [Plan]`) | Oral bioavailability `F >= 50% [Plan]`; brain-to-plasma `K_p,brain >= 0.8–1.0 [Plan]` | **Planned** (not run) |
| **ADME & CYP DDI Panel** | Human liver microsomes, `CYP1A2/2C9/2C19/2D6/3A4` inhibition/induction | `CYP IC50 > 25–50 µM [Plan]` across major isoforms | **Planned** (not run) |
| **In Vivo Rodent Remyelination** | IACUC-approved rat focal `1% [Plan]` LPC & mouse cuprizone (`n >= 12/arm [Plan]`) | Blinded TEM `g-ratio` reduction (`p < 0.001 [Plan]`), rodent VEP shortening (`>= 8.0 ms [Plan]`) | **Planned** (not run) |
| **GLP Safety Pharmacology** | ICH S7A/S7B battery (`hERG` patch-clamp, rat FOB, dog telemetry, respiratory) | `hERG IC50 > 30 µM [Plan]`; zero QTc prolongation | **Planned** (not run) |
| **GLP Repeat-Dose Toxicology** | `28-day [Plan]` & `90-day [Plan]` GLP rat + non-rodent oral toxicology | Empirical `NOAEL` yielding `>= 10x [Plan]` human-equivalent exposure margin | **Planned** (not run) |
| **GLP Genotoxicity (ICH S2R1)** | Bacterial Ames assay, human lymphocyte chromosomal aberration, rat micronucleus | Clean negative across all `3 [Plan]` standard genotoxicity assays | **Planned** (not run) |

---

## 6. CONCEPTUAL CHRONOTHERAPY & FUTURE PHASE 1/2 CLINICAL DESIGN (`[Plan — Contingent on IND]`)

*The clinical trial concepts below represent **prospective future study design hypotheses (`[Plan]`)** that may only be finalized and submitted to an IRB/FDA after completion of all Section 4–5 chemistry and GLP nonclinical requirements.*

### 6.1 Chronobiology Hypothesis (`[T1 / Plan]`)
Circadian regulation of oligodendrocyte precursor proliferation and myelin gene transcription (*Bmal1*, *Clock*) is described in third-party neurobiology literature (`[T2 — Literature]`). The `13.1-hour [T1 — Model Output]` inter-dose interval generated by the `Cl(16,4)` phase model is a **testable chronopharmacokinetic hypothesis (`[T1 / Plan]`)**, to be compared experimentally against standard `12.0-hour [Plan]` `b.i.d.` and `24.0-hour [Plan]` `q.d.` schedules in preclinical PK/PD models before any human adoption.

### 6.2 Conceptual Future Phase 1 & Phase 2a Framework (`[Plan]`)
* **Future Phase 1 FIH (`[Plan]`):** Single and Multiple Ascending Dose (`SAD/MAD`) safety, tolerability, and PK study in `32–36 [Plan]` healthy adult volunteers following FDA IND clearance (`21 CFR Part 312`).
* **Future Phase 2a Proof-of-Concept (`[Plan]`):** Randomized (`1:1 [Plan]`), double-blind, placebo-controlled `24–52 week [Plan]` study in `N = 60 [Plan]` adults (`18–65 years [Plan]`, McDonald 2017 RRMS or active SPMS, `EDSS 2.0–6.5 [Plan]`, baseline VEP `P100 > 118.0 ms [Plan]`).
  - *Proposed Primary Endpoint (`[Plan]`):* Mean change from baseline to Week `24 [Plan]` in ISCEV-standard full-field VEP `P100` latency (analyzed by `ANCOVA` / `MMRM`, two-sided `alpha = 0.05 [Plan]`).
  - *Proposed Secondary & Safety Endpoints (`[Plan]`):* `3T` MRI lesion `MTR` and `DTI` radial diffusivity, Simoa `sNfL` and `GFAP`, `EDSS` / `T25FW` / `9HPT`, and `CTCAE v5.0` adverse-event monitoring with clinician-governed DSMB stopping rules.

---

## 7. PEER-REVIEWED THIRD-PARTY REFERENCES (`[T2 — Literature]`)

1. **Bjornevik K, et al.** Longitudinal analysis reveals high prevalence of Epstein-Barr virus associated with multiple sclerosis. *Science*. 2022;375(6578):296-301.
2. **Lanz TV, et al.** Clonally expanded B cells in multiple sclerosis bind EBV EBNA1 and GlialCAM. *Nature*. 2022;603:321-327.
3. **Chen Y, et al.** GPR17 regulates oligodendrocyte differentiation and myelination in the central nervous system. *Nature Neuroscience*. 2021;24(6):802-814.
4. **Fumagalli M, Lecca D, Abbracchio MP.** Pharmacological antagonism of GPR17 promotes remyelination in models of demyelinating disease. *Front. Cell. Neurosci.* 2019;13:288.
5. **Clene Nanomedicine / UT Southwestern.** Phase 2 Study of CNM-Au8 in Multiple Sclerosis (REPAIR-MS). *ClinicalTrials.gov: NCT03993171*.
6. **Green AJ, et al.** Clemastine fumarate as a remyelinating therapy for multiple sclerosis (ReBUILD). *The Lancet*. 2017;390(10111):2481-2489.
7. **Cadavid D, et al.** Safety and efficacy of opicinumab in acute optic neuritis (RENEW). *The Lancet Neurology*. 2017;16(3):189-199.
8. **Kuhlmann T, et al.** Oligodendrocyte precursor cell recruitment and differentiation in chronic multiple sclerosis lesions. *Brain*. 2008;131(7):1749-1758.
9. **Lassmann H, van Horssen J, Mahad D.** Progressive multiple sclerosis: pathology and pathogenesis. *Nat. Rev. Neurol.* 2012;8(11):647-656.

---

**END OF RELABELED HYPOTHESIS & PLANNED STUDY SPECIFICATION**  
*Remediated per `EVIDENCE_STATUS_REGISTER.md` Section 3, Action 1 (`DUVAST-LAB CAT-21` Compliant).*
