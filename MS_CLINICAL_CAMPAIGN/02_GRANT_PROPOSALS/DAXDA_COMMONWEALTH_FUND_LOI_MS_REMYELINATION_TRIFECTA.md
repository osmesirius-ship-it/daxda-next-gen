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

# LETTER OF INQUIRY (LOI): HEALTH SYSTEMS & TRANSLATIONAL RESEARCH PROPOSAL

<!-- CAT-21-METADATA: {"max_empirical_tier": "T1", "allowed_tiers": ["T1", "T2", "Plan", "SW"], "document_role": "GRANT_LOI_DRAFT", "requires_reviewer_signoff": true} -->

> [!IMPORTANT]
> **EVIDENCE-TIER DISCLOSURE (`EVIDENCE_STATUS_REGISTER.md` / `DUVAST-LAB CAT-21`)**
> All quantitative figures in this LOI carry explicit evidence-tier tags (`[T2 — Literature]`, `[T1 — Model Output]`, `[SW — Software Verification]`, `[Plan]`). **Zero wet-lab, animal, or clinical outcomes have been measured by DAXDA for `MS-REF-GEN-0231` to date.** Prior draft language that described `T1` optimizer numbers (`120.0 m/s`, `99.49%`, `13.13 nM`) as preclinical outcomes or assumed immediate Phase 1 readiness prior to medicinal chemistry and bench validation has been removed and reframed strictly as a staged `"we propose to test..."` research and health-equity delivery modeling program.
> *Pre-submission gate:* Requires external pharmacologist & regulatory consultant review (`EVIDENCE_STATUS_REGISTER.md` Section 3, Action 5).

**Funder Target:** The Commonwealth Fund — Health System Delivery, Affordability & Equity Program  
**Submitting Entities:** AMERICAN MILESTONE INC (SAM.gov UEI: `MXEFU6TQJUB9`, CAGE: `214X7`) in partnership with DAXDA AI, LLC (Ohio Doc #`202628904766` / #`F700972`)  
**Project Title:** Equitable Oral Neuro-Repair Delivery Modeling & Preclinical Bench Falsification of a Multi-Target Multiple Sclerosis Remyelination Hypothesis  
**Project Identifier:** `DAXDA-CMWF-LOI-V2-TIER-AUDITED`  
**Computational Lead:** Nicole Bess (Managing Member, DAXDA AI, LLC)  
**Co-Founder & COO:** Alexander Tsutskiridze  
**Contact:** `osmesirius@gmail.com`  

---

## 1. STATEMENT OF PROBLEM AND PURPOSE OF GRANT

### 1.1 Structural & Cost Inequities in Multiple Sclerosis Care (`[T2 — Literature]`)
Multiple Sclerosis (MS) affects `> 2.8 million [T2 — Literature]` individuals worldwide and `~1 million [T2 — Literature]` Americans. Current approved Disease-Modifying Therapies (DMTs) reduce acute relapses by `50–70% [T2 — Literature]` via immunosuppression, yet **`0 [T2 — Literature]` approved agents repair chronically demyelinated axons or halt Progression Independent of Relapse Activity (PIRA)**. Moreover:
1. **Specialty Biologic Cost Burden (`[T2 — Literature]`):** Infused and specialty MS DMTs typically cost `$70,000–$115,000/year [T2 — Literature]` per patient, straining Medicaid, Medicare, and safety-net budgets and driving high out-of-pocket non-adherence.
2. **Access & Disparities (`[T2 — Literature]`):** Black, Hispanic, rural, and Medicaid-insured Americans with MS experience earlier disability accumulation (`EDSS >= 4.0–6.0 [T2 — Literature]`) and reduced access to hospital infusion centers.
3. **Biological Multi-Pathway Barrier (`[T2 — Literature]`):** Literature implicates `32-fold [T2 — Literature]` EBV risk elevation (Bjornevik et al., *Science* 2022), `GPR17`-mediated OPC maturation arrest (Chen et al., *Nat. Neurosci.* 2021), and axonal `ATP`/`NAD+` bioenergetic deficits (`NCT03993171`).

### 1.2 Purpose of Grant: Staged Preclinical Hypothesis Testing + Health-Equity Oral Delivery Modeling (`[T1 / Plan]`)
Over `5,394 [SW]` optimization generations (`216.0 hours [SW]`), DAXDA's `Cl(16,4)` software generated a **computational multi-target hypothesis (`MS-REF-GEN-0231`, `[T1 — Model Output]`)** suggesting that oral co-modulation of three pathways—`GPR17` antagonism (modeled parameter `Ki = 13.13 nM [T1 — Model Output]`, `93.5% [T1 — Model Output]` modeled occupancy), redox/bioenergetic catalysis (`472.4 pmol/cell [T1 — Model Output]` modeled `ATP` parameter at `8.02 µM [T1 — Model Output]`), and `EBV` lytic suppression (`96.5% [T1 — Model Output]` modeled weight, composite optimizer score `0.9662 [T1 — Model Output]`)—could outperform single-target oral remyelination candidates (`clemastine` `-1.7 ms [T2 — Literature]` in ReBUILD). *(Note: Optimizer upper-bound variables such as `120.0 m/s [T1 — Model Output]` and `99.49% [T1 — Model Output]` are mathematical ceiling outputs, **not** experimental data, and no novel molecule has yet been synthesized.)*

 consistent with The Commonwealth Fund's mission in health-system affordability and equitable care delivery, **we propose a two-track `24-month [Plan]` investigation**:
1. **Track A — Health-Economics & Safety-Net Oral Access Modeling (`[Plan]`):** Quantify Medicare/Medicaid budget-impact scenarios comparing lifelong `$70k–$115k/yr [T2 — Literature]` infused immunosuppressants against hypothetical finite-course oral remyelinating regimens delivered in community and rural outpatient neurology clinics (`[Plan]`).
2. **Track B — Pre-Registered Preclinical Falsification Using Defined Oral Tool Compounds (`[Plan]`):** Partner with an academic/CRO neurobiology laboratory to test structurally defined, CoA-verified oral tool compounds (`msr_defined_reference_smiles_registry.csv`) in human iPSC-OPC `6×6 [Plan]` synergy matrices (`Z' >= 0.5 [Plan]`) and blinded rodent `LPC` demyelination (`n = 60 [Plan]` rats), establishing whether empirical `T3`/`T4` data justify future IND-enabling investment.

---

## 2. TARGET AUDIENCES (`[Plan]`)

1. **Medicaid, Dual-Eligible, and Rural MS Patients (`[Plan]`):** Populations with active SPMS or incomplete RRMS recovery (`EDSS 3.0–6.5 [Plan]` modeling strata) who lack infusion-center access.
2. **Community Neurology & FQHC Referral Networks (`[Plan]`):** Evaluating decentralized oral-regimen monitoring workflows and clinician-in-the-loop biomarker triage.
3. **CMS, State Medicaid Directors, & Health Economists (`[Plan]`):** Open-source Markov cost-effectiveness and value-based reimbursement models tied strictly to validated clinical endpoints rather than computational projections.

---

## 3. PHASED `24-MONTH` WORK PLAN & GATES (`[Plan]`)

| Period | Workstream Deliverable | Pre-Registered Gate (`[Plan]`) |
|:--|:--|:--|
| **Q1–Q2 (`M1–M6 [Plan]`)** | Medicaid/Medicare MS claims cost-burden baseline (`[T2/Plan]`) + Defined tool-compound CoA verification (`CAT-25`) | Qualified health-economist & pharmacologist protocol sign-off (`[Plan]`) |
| **Q3–Q4 (`M7–M12 [Plan]`)** | Blinded iPSC-OPC & primary rat OPC `6×6 [Plan]` synergy + Seahorse `ATP` assays (`Track B1`) | `Z' >= 0.5 [Plan]`, `p < 0.01 [Plan]` synergy vs. single-agent `clemastine` `[T2]`; stop wet-lab track if falsified |
| **Q5–Q6 (`M13–M18 [Plan]`)** | Conditional IACUC rat `1% [Plan]` `LPC` demyelination (`n = 60 [Plan]`, TEM `g-ratio` & rat VEP) + Community neurology access survey (`n = 15 [Plan]` clinics) | Blinded `g-ratio` improvement (`p < 0.001 [Plan]`) & rat VEP shortening (`>= 6.0–8.0 ms [Plan]`) |
| **Q7–Q8 (`M19–M24 [Plan]`)** | Open-source CMS/Medicaid Oral Neuro-Repair Policy Report & Pre-IND readiness gap assessment | Independent peer review & raw-data publication (`[Plan]`) |

---

## 4. PROPOSED BUDGET SUMMARY (`24 Months [Plan]`)

| Workstream | `24-Month` Budget (`[Plan]`) | Allocation Purpose (`[Plan]`) |
|:--|:--:|:--|
| **Track A: Health Economics, Medicaid/Medicare Markov Modeling & Equity Policy** | `$320,000 [Plan]` | Health-services researchers, claims dataset licensing, `15-clinic [Plan]` safety-net delivery study, policy report |
| **Track B: Defined Tool-Compound OPC Synergy & Conditional Rat `LPC` CRO Validation** | `$295,000 [Plan]` | CoA-verified tool compounds, blinded iPSC/rat OPC assays, milestone-gated IACUC rat TEM/VEP study |
| **Independent Biostatistical, Regulatory & Ethics Oversight (`DUVAST-LAB`)** | `$60,000 [Plan]` | Independent biostatistician, regulatory gap audit, open data/code repository |
| **TOTAL PROPOSED LOI REQUEST** | **`$675,000 [Plan]`** | *Replaces prior un-staged `$4.85M / $11.25M` clinical trial budget until `T3/T4` gates pass* |

---
*Remediated per `EVIDENCE_STATUS_REGISTER.md` Section 3, Action 2 (`DUVAST-LAB CAT-21` Compliant).*
