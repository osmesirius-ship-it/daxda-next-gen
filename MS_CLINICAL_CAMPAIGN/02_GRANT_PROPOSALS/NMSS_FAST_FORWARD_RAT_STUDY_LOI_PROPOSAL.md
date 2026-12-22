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

# NATIONAL MULTIPLE SCLEROSIS SOCIETY (NMSS)
## Fast Forward Commercial Development Program — Pre-Application Letter of Intent (LOI)

<!-- CAT-21-METADATA: {"max_empirical_tier": "T1", "allowed_tiers": ["T1", "T2", "Plan", "SW"], "document_role": "GRANT_LOI_DRAFT", "requires_reviewer_signoff": true} -->

> [!IMPORTANT]
> **EVIDENCE-TIER TRANSPARENCY NOTICE (`EVIDENCE_STATUS_REGISTER.md` / `CAT-21`)**
> Every quantitative figure in this LOI carries an explicit evidence-tier tag:
> - **`[T2 — Literature]`**: Published, peer-reviewed third-party finding.
> - **`[T1 — Model Output]`**: Deterministic computational optimizer parameter from DAXDA `Cl(16,4)` simulations (human-assigned objective functions; **not** a measured biological or preclinical outcome).
> - **`[SW — Software Verification]`**: Software execution count or determinism check.
> - **`[Plan]`**: Proposed experimental cohort size, target Go/No-Go threshold, or milestone budget item to be tested under this grant.
> *Pre-submission gate:* Requires external MS pharmacologist sign-off per `EVIDENCE_STATUS_REGISTER.md` Section 3, Action 5 before portal upload.

**Project Title:** Preclinical Testing of a Multi-Target Remyelination Hypothesis (`GPR17` Antagonism + Bioenergetic Support + `EBV` Lytic Suppression) Using Defined Tool Compounds in Primary Rat OPCs and Focal Demyelination  
**Funding Mechanism:** NMSS Fast Forward Commercial Development Award (Preclinical Proof-of-Concept Track)  
**Submission Portal:** ProposalCentral (`https://proposalcentral.com/`)  
**Applicant Entity:** DAXDA AI, LLC (Ohio Doc #`202628904766` / Filing #`F700972`)  
**Partner Organization:** AMERICAN MILESTONE INC (CAGE: `214X7` | SAM.gov UEI: `MXEFU6TQJUB9`)  
**Computational Lead:** Nicole Bess, Managing Member, DAXDA AI, LLC (`osmesirius@gmail.com`) *(Wet-lab Pharmacology PI / CRO Study Director to be co-designated prior to submission `[Plan]`)*  
**Co-Founder & COO:** Alexander Tsutskiridze  
**Computational Platform:** DAXDA `Helix-Science` (`Cl(16,4)` multi-objective hypothesis engine `[SW / T1]`)  
**Target Indication:** Relapsing-Remitting MS (RRMS) & Progressive MS (SPMS/PPMS) Remyelination Discovery  
**Total Funding Requested:** `$295,000 [Plan]` (Core `7-Month [Plan]` Study) | Optional Expanded Scope: `$390,000 [Plan]` (`9-Month [Plan]` Multi-Dose & iPSC-OPC Cross-Check)  

---

## 1. EXECUTIVE SUMMARY & SCIENTIFIC RATIONALE

### 1.1 Unmet Clinical Problem (`[T2 — Literature]`)
More than `2.8 million [T2 — Literature]` people worldwide (`~1 million [T2 — Literature]` in the US) live with Multiple Sclerosis (MS). While `> 12 [T2 — Literature]` approved Disease-Modifying Therapies (DMTs) reduce annualized relapse rates by `50–70% [T2 — Literature]` via peripheral immunomodulation, **`0 [T2 — Literature]` approved therapies stimulate endogenous CNS remyelination or reverse chronic demyelinated neuro-axonal deficits**.

Published literature identifies three convergent barriers to remyelination:
1. **OPC Maturation Arrest (`[T2 — Literature]`):** Oligodendrocyte Precursor Cells (OPCs) recruit to chronic MS plaques (Kuhlmann et al., *Brain* 2008) but stall prior to myelin sheath assembly under pathological `GPR17` checkpoint signaling (Chen et al., *Nat. Neurosci.* 2021; Fumagalli et al., *Front. Cell. Neurosci.* 2019).
2. **Metabolic & Bioenergetic Bottleneck (`[T2 — Literature]`):** Synthesizing lipid-dense myelin membranes imposes high `NAD+/NADH` and `ATP` demand; catalytic gold-nanocrystal redox support (`CNM-Au8`) is under third-party Phase 2 clinical evaluation (`NCT03993171`, REPAIR-MS).
3. **Epstein-Barr Virus (`EBV`) Persistence (`[T2 — Literature]`):** EBV infection increases MS risk `32-fold [T2 — Literature]` (Bjornevik et al., *Science* 2022) and drives `EBNA1`–`GlialCAM` cross-reactivity (Lanz et al., *Nature* 2022). Single-target clinical remyelination trials (`clemastine` `-1.7 ms [T2 — Literature]` in ReBUILD; `opicinumab` `-3.2 ms [T2 — Literature]` per-protocol in RENEW) achieved modest effect sizes, motivating systematic combination testing.

### 1.2 Computational Hypothesis (`[T1 — Model Output]`) & Defined Test-Article Strategy (`[Plan]`)
Across `5,394 [SW]` optimization generations (`216.0 hours [SW]`), our `Cl(16,4)` multi-objective computational model ranked a three-pathway synergy hypothesis (`MS-REF-GEN-0231`, composite model score `0.9662 [T1 — Model Output]`):
1. **Axis A (`GPR17` Antagonism):** Model output target affinity parameter `Ki = 13.13 nM [T1 — Model Output]` (`93.5% [T1 — Model Output]` modeled occupancy).
2. **Axis B (Redox / Bioenergetic Support):** Model output concentration parameter `8.02 µM [T1 — Model Output]` (`472.4 pmol/cell [T1 — Model Output]` modeled `ATP` state variable).
3. **Axis C (`EBV` Lytic Pathway Suppression):** Model output suppression parameter `96.5% [T1 — Model Output]`, paired with a modeled BBB score `0.807 [T1 — Model Output]` and `13.1-hour [T1 — Model Output]` dosing-interval hypothesis.

**Strict Epistemic Scope:** Vector `MS-REF-GEN-0231` is a mathematical parameter profile (`[T1 — Model Output]`), **not** an existing synthesized molecule, and **zero wet-lab or animal experiments have been conducted by DAXDA to date**. Rather than making unverified novel-chemistry claims, **we propose to test structurally defined, CoA-verified reference tool compounds** (`msr_defined_reference_smiles_registry.csv`, e.g., defined `GPR17` antagonist `HAMI 3379` `[T2]` + defined `NAD+`/nanocatalytic bioenergetic co-factors + defined lytic-pathway inhibitors) single vs. combination in blinded CRO assays to determine empirically whether multi-axis combination outperforms single-target `clemastine` `[T2]`.

---

## 2. PROPOSED SPECIFIC AIMS & FALSIFIABLE GO/NO-GO GATES (`[Plan]`)

### Aim 1 (`Months 1–2 [Plan]`): Test Combination vs. Single-Agent OPC Maturation & Bioenergetics Ex Vivo
- **Assay Design (`[Plan]`):** Isolate primary `A2B5+` cortical OPCs from `P1–P2` Sprague-Dawley rat pups (`>= 3 [Plan]` independent biological preps). Evaluate defined Axis A (`GPR17` antagonist) and Axis B (bioenergetic cofactor) tool compounds (`1 nM` to `10 µM [Plan]` concentration matrix, `6 × 6 [Plan]` Bliss/Loewe synergy grid) against vehicle (`0.1% [Plan]` DMSO) and `1 µM [Plan]` `clemastine` `[T2]` positive control. Quantify `MBP+` multipolar maturation at `72 h` and `96 h [Plan]` alongside Seahorse XFe96 `OCR`/`ATP` production rate; test Axis C lytic inhibition in `Akata`/`Raji` B-cell conditioned-medium glial co-cultures (`[Plan]`).
- **Pre-Registered Go/No-Go Gate 1 (`[Plan]`):** Assay quality `Z' >= 0.5 [Plan]`; combination achieves statistically significant (`p < 0.01 [Plan]`) synergy (`Bliss excess > 10% [Plan]`) and `>= 1.5x [Plan]` higher `MBP+` myelinating index and `ATP` synthesis rate than single-agent `clemastine` without cytotoxicity (`>= 85% [Plan]` viability). **If unmet, the `T1` synergy hypothesis is falsified and Aim 2 does not proceed.**

### Aim 2 (`Months 3–5 [Plan]`): Blinded In Vivo Rat Focal Demyelination (`LPC`) Proof-of-Concept
- **IACUC-Approved CRO Study (`[Plan]`):** Stereotaxic `1% [Plan]` lysolecithin (`LPC`) focal demyelination in adult Sprague-Dawley rats (`n = 12/arm [Plan]`, `5 [Plan]` arms = `60 [Plan]` rats total: Sham, Vehicle, Best Single Agent, Lead Defined Combination Low/High, `Clemastine` `[T2]` Comparator), dosed Days `3–21 [Plan]` post-lesion.
- **Blinded Endpoints (`[Plan]`):** Corpus callosum TEM `g-ratio` (`>= 150 [Plan]` axons/animal), `Olig2+/CC1+` and `Caspr/Nav1.6` nodal IHC, longitudinal rat VEP `P100` latency (`Days 0, 7, 14, 21 [Plan]`), and Simoa serum `sNfL` / `GFAP`.
- **Pre-Registered Go/No-Go Gate 2 (`[Plan]`):** Statistically significant TEM `g-ratio` reduction (`p < 0.001 [Plan]`), `>= 6.0–8.0 ms [Plan]` rat VEP latency improvement vs. vehicle, and `>= 30–40% [Plan]` `sNfL` reduction vs. vehicle.

### Aim 3 (`Months 6–7 [Plan]`): Rodent Pharmacokinetics, BBB Partitioning, & 28-Day Tolerability
- **PK & DRF Screen (`[Plan]`):** Cannulated Sprague-Dawley rat PK (`n = 6/timepoint [Plan]` over `48 h [Plan]`, `LC-MS/MS` & `ICP-MS`) measuring plasma/brain `AUC` and `K_p,brain`, plus a `28-day [Plan]` repeat-dose tolerability screen (`n = 10/sex/group [Plan]` across `3 [Plan]` dose levels + vehicle = `80 [Plan]` rats; clinical chemistry, CBC, necropsy histopathology).
- **Pre-Registered Go/No-Go Gate 3 (`[Plan]`):** Oral bioavailability `F >= 40–50% [Plan]`, unbound brain exposure exceeding `in vitro EC50` (`K_p,uu >= 0.3 [Plan]` or total `K_p,brain >= 0.8 [Plan]`), and `28-day` `NOAEL` margin `>= 10x [Plan]` efficacious exposure.

---

## 3. MILESTONE SCHEDULE & BUDGET SUMMARY (`[Plan]`)

| Budget Line Item | Core `7-Mo` (`[Plan]`) | Expanded `9-Mo` (`[Plan]`) | Scope (`[Plan]`) |
|:--|:--:|:--:|:--|
| **1. Primary Rat OPC & Seahorse XF Synergy Matrix** | `$35,000 [Plan]` | `$50,000 [Plan]` | Rat OPC preps (`n>=3`), `6×6` Bliss grid, human iPSC-OPC cross-check in expanded option |
| **2. Defined Tool-Compound Sourcing, CoA & Formulation** | `$40,000 [Plan]` | `$55,000 [Plan]` | Analytical CoA/HPLC purity verification (`>=98%`), dosing vehicle stability |
| **3. IACUC Rat `LPC` Focal Demyelination (`n=60` / `n=80`)** | `$75,000 [Plan]` | `$105,000 [Plan]` | Stereotaxic surgery, `21-day` blinded dosing, animal husbandry |
| **4. Blinded TEM `g-Ratio` & Nodal IHC** | `$35,000 [Plan]` | `$45,000 [Plan]` | Ultrathin sectioning, blinded stereology |
| **5. Rat VEP & Ex Vivo `CAP` Electrophysiology** | `$30,000 [Plan]` | `$40,000 [Plan]` | Longitudinal visual evoked potentials & optic/callosal `CAP` |
| **6. Simoa Rat `sNfL` & `GFAP` Biomarkers** | `$15,000 [Plan]` | `$20,000 [Plan]` | Multiplex digital ELISA assays |
| **7. Rat PK (`LC-MS/MS`) & `28-Day` Tolerability** | `$45,000 [Plan]` | `$55,000 [Plan]` | Plasma/brain `K_p` + `28-day` DRF clinical pathology |
| **8. Independent Biostatistical Audit & Raw-Data Archive** | `$20,000 [Plan]` | `$20,000 [Plan]` | `DUVAST-LAB` hash-sealed raw data package & blinded statistical report |
| **TOTAL DIRECT REQUEST** | **`$295,000 [Plan]`** | **`$390,000 [Plan]`** | *100% Milestone-Gated Preclinical Study Budget* |

---
*Remediated per `EVIDENCE_STATUS_REGISTER.md` Section 3, Action 2 (`DUVAST-LAB CAT-21` Compliant).*
