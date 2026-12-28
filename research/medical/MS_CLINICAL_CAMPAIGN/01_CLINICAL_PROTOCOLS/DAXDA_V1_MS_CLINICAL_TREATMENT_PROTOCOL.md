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

# INTERNAL HYPOTHESIS & CONCEPTUAL TRIAL DESIGN NOTE — MS REMYELINATION
## Conceptual Multi-Target Study Framework (`MS-REF-GEN-0231` — Not a Clinical Treatment Protocol)

<!-- CAT-21-METADATA: {"max_empirical_tier": "T1", "allowed_tiers": ["T1", "T2", "Plan", "SW"], "filing_status": "UNFILED_CONCEPT_PROTOCOL", "compound_synthesized": false, "smiles_defined": false} -->

> [!CAUTION]
> **CLINICAL QUARANTINE & EVIDENCE-TIER NOTICE (`CAT-21` ENFORCED)**
> - **Do Not Use for Patient Care:** No IND, no IRB approval, and no synthesized drug substance exist for `MS-REF-GEN-0231`. This document **must never** be given to patients or clinicians as a usable medical treatment protocol.
> - **All Candidate Numbers Are Model Outputs (`[T1]`) or Future Study Targets (`[Plan]`):** Prior draft wording suggesting preclinical validation models had already measured `120.0 m/s` conduction restoration or PK parameters (`F = 74.2%`, `T1/2 = 22.4 h`) has been withdrawn. Every optimizer figure is strictly labeled `[T1 — Model Output]`, and every assay/PK/clinical benchmark is strictly labeled `[Plan — Proposed Target]`.

**Document ID:** `DAXDA-MED-MS-CONCEPT-NOTE-V2` (Supersedes v1.0 draft)  
**Campaign Reference:** `CAMPAIGN-216H-MS-REPAIR-V1` (`[SW / T1]`)  
**Candidate Vector:** `MS-REF-GEN-0231` (`[T1 — Model Output]`; unstructured parameter vector, no SMILES defined)  
**Computational Architect:** Nicole Bess  
**Regulatory Status:** **Pre-synthesis concept only (`[T1 / Plan]`) — No IND or IRB filing**

---

## 1. Executive Summary (`[T2 — Literature]` + `[T1 — Model Output]`)

Multiple Sclerosis (MS) involves autoimmune demyelination associated with Epstein-Barr Virus (`32-fold [T2 — Literature]` risk increase; Bjornevik et al., *Science* 2022) and differentiation arrest of Oligodendrocyte Precursor Cells (OPCs) regulated by `GPR17` (`[T2 — Literature]`). Existing approved DMTs reduce acute relapses (`50–70% [T2 — Literature]`) without directly driving CNS remyelination.

Using `5,394 [SW — Run Parameter]` generations (`216.0 hours [SW — Run Parameter]`) of `Cl(16,4)` multi-objective optimization, DAXDA generated a **computational multi-target hypothesis (`[T1 — Model Output]`)** (`MS-REF-GEN-0231`) proposing coordinated targeting of:
1. **GPR17 Antagonism Objective:** Modeled affinity parameter `Ki = 13.13 nM [T1 — Model Output]` (`93.5% [T1 — Model Output]` modeled occupancy).
2. **Cellular Bioenergetic Support Objective:** Modeled `8.02 µM [T1 — Model Output]` catalytic dose parameter (`472.4 pmol/cell [T1 — Model Output]` modeled `ATP` flux variable, motivated by third-party `CNM-Au8` literature `[T2]`).
3. **EBV Lytic Suppression Objective:** Modeled `96.5% [T1 — Model Output]` lytic-pathway suppression parameter.

*Note on Optimizer Ceiling Values:* The optimizer's objective scores—`120.0 m/s [T1 — Model Output]` velocity parameter (pinned at the upper peripheral `Aα` physiological ceiling), `99.49% [T1 — Model Output]` maturation index, `99.8% [T1 — Model Output]` inflammation index, and `0.9662 [T1 — Model Output]` composite score—are **mathematical model outputs on human-assigned equations, NOT preclinical or clinical experimental results**.

---

## 2. Target Formulation & PK Engineering Hypotheses (`[Plan — Unmeasured]`)

All delivery and pharmacokinetic quantities below are **target engineering specifications (`[Plan]`)** or **`[T1 — Model Output]`** design parameters to be tested experimentally once defined molecules (with verified SMILES/CoA) are synthesized:

| Parameter | Target / Modeled Value | Tier Label | Status |
|:--|:--:|:--|:--|
| **Delivery Concept** | Enteric multiparticulate or combination oral regimen | `[Plan]` | Conceptual design only |
| **Modeled BBB Score (`P_app` index)** | `0.807` (dimensionless) | `[T1 — Model Output]` | Optimizer variable; not a measured transwell permeability |
| **Target Nanoparticle `Z`-Average** | `< 100 nm` (illustrative `38.4 nm` design point) | `[Plan]` | Not yet manufactured or measured by DLS |
| **Target Zeta Potential** | `<= -20 mV` (illustrative `-24.8 mV` design point) | `[Plan]` | Not yet measured |
| **Target Oral Bioavailability (`F`)** | `>= 50%` (illustrative `74.2%` model target) | `[Plan]` | Requires rodent LC-MS/MS PK study |
| **Target Plasma / CNS Half-Life** | `12–24 h` plasma / `>= 24 h` CNS | `[Plan]` | Requires in vivo PK measurement |

---

## 3. Chronotherapy & Conceptual Future Study Phases (`[T1 / Plan]`)

* **Chronotherapy Hypothesis (`13.1 hours [T1 — Model Output]`):** The `13.1-hour [T1 — Model Output]` inter-dose interval is a computational phase-alignment hypothesis designed to be tested against standard `12.0-hour [Plan]` `b.i.d.` dosing in preclinical rodent PK/PD experiments before any human protocol is written.
* **Conceptual Future Clinical Structure (`[Plan — Requires Chemistry, GLP Tox, IND, and IRB]`):**
  - *Conceptual Stage 1 (`Weeks 1–4 [Plan]`):* Safety, tolerability, and dose-escalation monitoring (`CTCAE v5.0`, hepatic/renal labs, `12-lead` ECG).
  - *Conceptual Stage 2 (`Weeks 5–24 [Plan]`):* Proof-of-concept biomarker evaluation on full-field VEP `P100` latency, `3T` MRI lesion `MTR`/`DTI`, and Simoa `sNfL`.
  - *Conceptual Stage 3 (`Weeks 25–52 [Plan]`):* Durability follow-up on `EDSS`, `T25FW`, and `9HPT` under independent DSMB oversight.

---

## 4. Required Translational Preconditions (`[Plan]`)

1. **Defined Chemistry (`CAT-25`):** Select and verify canonical SMILES and CoAs for reference tool compounds (`ROBOTIC_MEDICAL_DISCOVERY_LABS/msr_defined_reference_smiles_registry.csv`).
2. **Bench Validation (`T3`):** Execute blinded iPSC-OPC differentiation and Seahorse bioenergetic assays (`02_MS_REMYELINATION_ROBOTIC_LAB_DESIGN.md`).
3. **Animal & GLP Nonclinical Package (`T4`):** Complete IACUC-approved rodent remyelination (`LPC`/cuprizone) and standard ICH GLP safety pharmacology/toxicology in two species.
4. **Regulatory & Ethics Clearance (`T6`):** Obtain FDA IND clearance (`21 CFR 312`) and institutional IRB approval prior to any human clinical investigation.

---
*Remediated per `EVIDENCE_STATUS_REGISTER.md` Section 3, Action 1 (`DUVAST-LAB CAT-21` Compliant).*
