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

# INTERNAL DRAFT REGULATORY TEMPLATE — CTD MODULE 2 STRUCTURE (NOT FILED)
## Conceptual Regulatory Planning Outline for Future Multi-Target MS Remyelination Program

<!-- CAT-21-METADATA: {"max_empirical_tier": "T1", "allowed_tiers": ["T1", "T2", "Plan", "SW"], "filing_status": "UNFILED_INTERNAL_DRAFT_TEMPLATE", "compound_synthesized": false, "smiles_defined": false} -->

> [!CAUTION]
> **MANDATORY EVIDENCE-TIER & REGULATORY STATUS DISCLOSURE (`CAT-21` ENFORCED)**
> - **Regulatory Status:** **INTERNAL DRAFT TEMPLATE ONLY — NOT FILED WITH FDA OR ANY REGULATOR.** No Investigational New Drug (IND) application is active, no Breakthrough Therapy Designation request has been submitted or is eligible for submission, and no FDA correspondence exists on file.
> - **Statutory Requirement (FD&C Act §506(a)):** Breakthrough Therapy Designation requires both an active IND and *preliminary clinical evidence* in humans. Neither exists today.
> - **Compound Status (`MS-REF-GEN-0231` / `DAX-MS-0231`):** `[T1 — Model Output]` parameter vector only. **No molecular structure (no SMILES) has been defined and no compound has ever been synthesized or tested in vitro, in animals, or in humans.**
> - **Empirical Data Status:** **Zero wet-lab, CMC, toxicology, animal, or human clinical data exist for this candidate.** Every assay, pharmacokinetic parameter, safety test, and clinical endpoint listed below is a **`[Plan — Proposed Future Study / Target Acceptance Criterion]`** or **`[T2 — Literature Background]`**.

**Concept Identifier:** `MS-REF-GEN-0231` (`[T1 — Model Output]` Multi-Target Parameter Hypothesis: GPR17 Antagonism + Bioenergetic Support + EBV Lytic Suppression)  
**Sponsoring Entity (Proposed):** DAXDA AI, LLC (`[Plan]`)  
**Principal Computational Architect:** Nicole Bess  
**Computational Platform:** DAXDA `Helix-Science` (`Cl(16,4)` deterministic optimizer `[SW / T1]`)  
**Filing Status:** **UNFILED INTERNAL PLANNING TEMPLATE** (Removed prior erroneous draft placeholder; zero regulatory submissions made)  
**Prerequisite Bench Gate:** Defined tool-compound screening in `ROBOTIC_MEDICAL_DISCOVERY_LABS/02_MS_REMYELINATION_ROBOTIC_LAB_DESIGN.md` using verified SMILES from `msr_defined_reference_smiles_registry.csv` (`[Plan]`).

---

## 2.1 CTD MODULE 2 TEMPLATE TABLE OF CONTENTS (`[Plan]`)

* **2.2 Disease Background & Literature Rationale (`[T2 — Literature]` + `[T1 — Computational Hypothesis]`)**
* **2.3 Planned CMC & Formulation Development Targets (`[Plan — Not Yet Manufactured]`)**
* **2.4 Planned Nonclinical Pharmacology & GLP Toxicology Studies (`[Plan — Not Yet Performed]`)**
* **2.5 Planned Future Clinical Trial Design & Target Endpoints (`[Plan — Contingent on Chemistry, Preclinical Proof & IND]`)**
* **2.6 Statutory Prerequisites for Future Expedited FDA Pathways (`[T2 / Regulatory Reference]`)**

---

## 2.2 DISEASE BACKGROUND & COMPUTATIONAL HYPOTHESIS

### 2.2.1 Unmet Clinical Need in Multiple Sclerosis (`[T2 — Literature]`)
Multiple Sclerosis affects over `2.8 million [T2 — Literature]` people worldwide (`~1 million [T2 — Literature]` in the United States). Approved immunomodulatory Disease-Modifying Therapies (DMTs), including anti-CD20 monoclonal antibodies and S1P receptor modulators, reduce annualized clinical relapse rates by `50–70% [T2 — Literature]` by suppressing peripheral immune cell trafficking, but **zero FDA-approved therapies (`0 [T2 — Literature]`) are indicated to induce endogenous CNS remyelination or reverse chronic demyelinated neuro-axonal deficits** (Progression Independent of Relapse Activity, PIRA).

Third-party peer-reviewed literature establishes three biological contributors to remyelination failure:
1. **OPC Differentiation Arrest via GPR17 (`[T2 — Literature]`):** Pathological GPR17 signaling halts oligodendrocyte precursor cells (OPCs) prior to terminal `MBP+` myelination (Chen et al., *Nature Neuroscience* 2021; Fumagalli et al., *Front. Cell. Neurosci.* 2019).
2. **Axonal & Oligodendglial Bioenergetic Deficit (`[T2 — Literature]`):** Demyelinated axons face elevated `ATP` demand; catalytic gold-nanocrystal bioenergetic support (`CNM-Au8`) has third-party Phase 2 biomarker data in `NCT03993171` (REPAIR-MS) `[T2 — Literature]`.
3. **Epstein-Barr Virus Association (`[T2 — Literature]`):** Longitudinal sero-epidemiology demonstrates a `32-fold [T2 — Literature]` increased MS risk following EBV infection and molecular mimicry between EBNA1 and GlialCAM (Bjornevik et al., *Science* 2022; Lanz et al., *Nature* 2022).

### 2.2.2 DAXDA Multi-Target Computational Hypothesis (`[T1 — Model Output]`)
Across `5,394 [SW — Run Parameter]` optimizer generations (`216.0 hours [SW — Run Parameter]`), the DAXDA `Cl(16,4)` parameter optimizer ranked a three-axis target profile (`MS-REF-GEN-0231`) combining:
1. **GPR17 Antagonism Parameter:** Modeled target affinity `Ki = 13.13 nM [T1 — Model Output]` (`93.5% [T1 — Model Output]` modeled receptor occupancy parameter).
2. **Bioenergetic Flux Parameter:** Modeled cellular `ATP` support parameter `472.4 pmol/cell [T1 — Model Output]` at `8.02 µM [T1 — Model Output]` modeled concentration.
3. **EBV Lytic Suppression Parameter:** Modeled lytic-pathway suppression weight `96.5% [T1 — Model Output]`.

> [!IMPORTANT]
> **Epistemic Boundary on `T1` Optimizer Outputs:** Values from the `MS-REF-GEN-0231` run—including modeled conduction velocity `120.0 m/s [T1 — Model Output]` (pinned at the upper physiological peripheral `Aα` ceiling), `99.49% [T1 — Model Output]` maturation score, and `99.8% [T1 — Model Output]` inflammation score—are **purely mathematical optimizer outputs on human-assigned equations, NOT measured biological outcomes**. Before any drug-development claim can be made, specific chemical entities with verified SMILES and Certificates of Analysis (CoA) must be synthesized and tested experimentally.

---

## 2.3 PLANNED QUALITY / CMC DEVELOPMENT TARGETS (`[Plan — No Material Manufactured]`)

*Status: **Not synthesized or formulated.** All specifications below represent target engineering design criteria (`[Plan]`) to be evaluated only if defined lead molecules advance from screening.*

* **Proposed Delivery Concept (`[Plan]`):** Oral enteric-protected multiparticulate or co-administered combination regimen (`25 mg [Plan]` / `50 mg [Plan]` conceptual unit strengths).
* **Target Colloidal / Dissolution Acceptance Gates (`[Plan]`):**
  - Target nanoparticle hydrodynamic diameter `< 150 nm [Plan]` with polydispersity index `< 0.15 [Plan]`.
  - Target blood-brain barrier apparent permeability in `hCMEC/D3` transwell screening `P_app > 10 × 10^-6 cm/s [Plan]` and rodent brain-to-plasma partition ratio `K_p,brain >= 1.0 [Plan]`.
  - Target ICH Q1A stability study program (`6 months [Plan]` accelerated at `40°C / 75% RH`, `24 months [Plan]` real-time at `25°C / 60% RH`) and USP Apparatus II enteric acid-resistance (`< 5% [Plan]` release in `0.1 N HCl` over `2 hours [Plan]`).

---

## 2.4 PLANNED NONCLINICAL OVERVIEW (`[Plan — Zero Assays Conducted to Date]`)

*Status: **All prior draft placeholders describing completed assays have been withdrawn.** None of the studies below have been executed; they constitute the planned preclinical screening and IND-enabling roadmap (`[Plan]`).*

### 2.4.1 Planned Primary Pharmacodynamics Screening (`[Plan]`)
* **Stage 1 — Radioligand & Functional GPCR Assay (`[Plan]`):** Test defined, structurally verified GPR17 antagonists (e.g., tool compound `HAMI 3379` `[T2 — Literature]` and medicinal-chemistry analogs with verified SMILES) in recombinant human `GPR17` membranes; target screening gate `Ki < 25 nM [Plan]` and `> 500-fold [Plan]` selectivity over `P2Y` / `CysLT` off-targets.
* **Stage 2 — Primary Rat & Human iPSC-OPC Differentiation (`[Plan]`):** High-content `A2B5+ -> MBP+` maturation and Seahorse XF bioenergetic assay (`ROBOTIC_MEDICAL_DISCOVERY_LABS/02_MS_REMYELINATION_ROBOTIC_LAB_DESIGN.md`); pre-registered Go/No-Go gate `>= 75% [Plan]` `MBP+` conversion or statistically significant fold-improvement (`p < 0.01 [Plan]`, `Z' >= 0.5 [Plan]`) vs. vehicle and `clemastine` `[T2]` positive control.
* **Stage 3 — In Vivo Rodent Demyelination Models (`[Plan]`):** Blinded, IACUC-approved rat lysolecithin (LPC) and/or murine `0.2% [Plan]` cuprizone studies measuring corpus callosum TEM `g-ratio` and ex vivo compound action potentials (`CAP`), contingent on passing Stage 1–2 gates.

### 2.4.2 Planned IND-Enabling Safety Pharmacology & GLP Toxicology (`[Plan]`)
Before any human dosing or IND submission (`21 CFR Part 312`), the following standard GLP battery must be contracted and passed at qualified CROs:
* **ICH S7A/S7B Safety Pharmacology (`[Plan]`):** `hERG` patch-clamp (`target IC50 > 30 µM [Plan]`), rodent neurobehavioral FOB, respiratory plethysmography, and non-rodent cardiovascular telemetry.
* **28-Day & 90-Day GLP Repeat-Dose Toxicology (`[Plan]`):** Two mammalian species (rodent + non-rodent) to establish empirical `NOAEL` (`target >= 10x [Plan]` human-equivalent exposure margin) and `CYP` DDI profiling (`CYP1A2, 2C9, 2C19, 2D6, 3A4`).
* **ICH S2(R1) Genotoxicity Battery (`[Plan]`):** Bacterial reverse mutation (Ames), in vitro chromosomal aberration / micronucleus, and in vivo rodent micronucleus assays (**not yet performed**).

---

## 2.5 CONCEPTUAL FUTURE CLINICAL STUDY FRAMEWORK (`[Plan — No Clinical Trial Active or Approved]`)

*Status: **Conceptual future Phase 2 proof-of-concept template only.** No human subjects have been enrolled or dosed; execution requires completed medicinal chemistry, GLP toxicology, FDA IND clearance, and IRB approval.*

* **Conceptual Trial Schema (`[Plan]`):** Randomized, double-blind, placebo-controlled parallel-group study (`N = 60 [Plan]`, `1:1 [Plan]` allocation over `24–52 weeks [Plan]`) in adults (`18–65 years [Plan]`) with McDonald 2017 RRMS or active SPMS and baseline VEP `P100 > 118 ms [Plan]`.
* **Literature Benchmark Context (`[T2 — Literature]`):** In published third-party trials, `clemastine fumarate` (ReBUILD, Green et al., *Lancet* 2017) reported a VEP `P100` latency reduction of `1.7 ms/eye [T2 — Literature]`, and `opicinumab` (RENEW, Cadavid et al., *Lancet Neurol.* 2017) reported `-3.2 ms [T2 — Literature]` per-protocol in acute optic neuritis.
* **Proposed Candidate Clinical Endpoints (`[Plan]`):**
  - *Primary Endpoint (`[Plan]`):* Change from baseline to Week `24 [Plan]` in full-field pattern-reversal VEP `P100` latency (illustrative clinically meaningful target threshold: `<= -6.0 to -12.0 ms [Plan]` vs. placebo).
  - *Secondary Endpoints (`[Plan]`):* `3T` MRI lesion Magnetization Transfer Ratio (`MTR`), Diffusion Tensor Imaging (`DTI`) radial diffusivity, Simoa serum Neurofilament Light Chain (`sNfL`), and Expanded Disability Status Scale (`EDSS`).

---

## 2.6 STATUTORY PREREQUISITES FOR FUTURE EXPEDITED FDA DESIGNATIONS (`[T2 / Plan]`)

Under **Section 506(a) of the FD&C Act (`21 U.S.C. 356(a)`)** `[T2 — Statutory Reference]`, Breakthrough Therapy Designation cannot be requested on the basis of computational models (`T1`) or preclinical animal data (`T4`). The mandatory gating sequence is:

| Gate | Requirement | Current Status | Evidence Tier |
|:--|:--|:--|:--|
| **Gate 1** | Defined chemical entities (verified SMILES, synthesis, CoA) | **Not started** (tool compounds only in registry) | `[Plan]` |
| **Gate 2** | Replicated in vitro OPC & bioenergetic validation | **Not started** (lab design proposed) | `[Plan -> T3]` |
| **Gate 3** | IACUC-approved rodent remyelination & GLP toxicology | **Not started** | `[Plan -> T4]` |
| **Gate 4** | FDA Pre-IND meeting & active IND clearance (`21 CFR 312`) | **Not filed** | `[Plan -> T6]` |
| **Gate 5** | Preliminary human Phase 1b/2a clinical biomarker evidence | **Not started** (prerequisite for §506(a) BTD request) | `[Plan -> T5]` |

---

**TEMPLATE GOVERNANCE RECORD**  
*Document Classification:* `INTERNAL DRAFT REGULATORY TEMPLATE — UNFILED`  
*Remediated per:* `EVIDENCE_STATUS_REGISTER.md` Section 3, Action 1 (`DUVAST-LAB CAT-21` Compliant)
