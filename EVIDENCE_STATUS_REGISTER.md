<!--
Copyright 2024-2026 Nicole Bess
SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial

Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
OR a separately executed formal Commercial License Contract with Nicole Bess.
See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.
-->

# DAXDA Evidence Status Register — Computational Hypothesis vs. Confirmed Result

**Purpose:** a single source of truth for what grant proposals, investor decks, and regulatory correspondence may claim.
**Prepared:** 2026-12-10 · **Last Remediation Pass:** 2026-12-21 · **Review cadence:** before every external submission.
**Rule:** a claim may only be described using the wording allowed for its tier. DUVAST-01 `CAT-21` ([cat_21_evidence_tier_gate.py](DUVAST_01/categories/cat_21_evidence_tier_gate.py)) enforces this automatically.

---

## 1. Evidence tiers

| Tier | Meaning | Allowed wording | Forbidden wording |
|:--|:--|:--|:--|
| **T0 — Generated narrative** | Text produced by a template/LLM orchestrator; no calculation tied to real inputs | "concept", "speculative idea" | "derived", "proven", "test", "result" |
| **T1 — Computational hypothesis** | Deterministic computation on human-assigned or modelled inputs (incl. all Cl(16,4) Q scores) | "model predicts", "computational ranking suggests", "hypothesis" | "confirmed", "validated", "efficacy", any % treatment outcome |
| **T2 — Literature-established (third party)** | Published, peer-reviewed or regulator-cleared work by others | "established in the literature (cite)" | Implying DAXDA produced it |
| **T3 — In vitro / phantom result (DAXDA)** | Measured in DAXDA-controlled bench work with raw data + receipts | "in vitro data show…" (with n, CI) | "treats", "cures" |
| **T4 — In vivo animal result (DAXDA)** | IACUC-approved study with raw data | "in an animal model…" | Human efficacy claims |
| **T5 — Human clinical result** | IRB/FDA-governed trial data | Per trial results only | Beyond trial endpoints |
| **T6 — Regulatory decision** | Actual FDA/EMA letter or clearance on file | Exact regulator wording | Anything not in the letter |
| **SW — Software verification** | Code passes its own test suite (e.g. DUVAST) | "software checks pass" | "scientifically validated", "clinically verified" |

---

## 2. Register

### 2.1 Oncology / phonon laser

| Claim | Source | Tier | Status | Allowed external statement |
|:--|:--|:--|:--|:--|
| "Phonon laser cancer radiotherapy destroys cancer" | User request; no file | — | **Not supported.** DAXDA-PLO: physically obstructed (penetration ≈ 20 µm at 1 GHz, < 1 nm at THz) | Do not use |
| "We did a test on it in our grand suite" | [daxda_grand_suite_oncology_cancer_eradication.md](DAXDA-NEXTGEN/daxda-next-gen/docs/grand_challenge_suites/daxda_grand_suite_oncology_cancer_eradication.md) | **T0** | Procedurally generated; repeated template paragraphs; no data; proposes an **EM** waveform, not phonons; its own falsifier (pH 6.5→7.2) never measured | "An early generated concept note" at most |
| Phonon lasers exist as laboratory physics devices | Grudinin 2010, Beardsley 2010, Pettit 2019 | **T2** | Established (third party), verify citations | "Phonon lasers have been demonstrated in physics labs (cite)" |
| HIFU and histotripsy ablate tumours | FDA clearances / De Novo 2023 | **T2/T6 (third party)** | Established by others | "Focused ultrasound ablation is clinically established (cite)" |
| DAXDA-PLO Cl(16,4) ranking and acoustics | [CL16_4_PHONON_LASER_ONCOLOGY_REPORT.md](research/medical/CL16_4_PHONON_LASER_ONCOLOGY_AUDIT/outputs/CL16_4_PHONON_LASER_ONCOLOGY_REPORT.md) | **T1** | Reproducible (SHA-256 `387896df…`); inputs human-assigned | "Our computational feasibility audit concluded phonon lasers are not a viable tumour therapy; we are pursuing bench tests of phased-array focused ultrasound" |
| Robotic acoustic oncology lab | [DAXDA_ROBOTIC_LAB_DESIGN_DOCUMENT.md](research/medical/ROBOTIC_ACOUSTIC_ONCOLOGY_LAB/DAXDA_ROBOTIC_LAB_DESIGN_DOCUMENT.md) | Plan | Not built, not funded, no approvals | "Proposed lab" |

### 2.2 Electromagnetic waveform & bioelectric oncology (`DAXDA-EMO`)

| Claim | Source | Tier | Status | Allowed external statement |
|:--|:--|:--|:--|:--|
| "180° phase-conjugate EM waveform at $f_{\text{res}} = 1/(2\pi\sqrt{L_m C_m})$ cancels tumour bioelectric boundary" | [daxda_grand_suite_oncology_cancer_eradication.md](DAXDA-NEXTGEN/daxda-next-gen/docs/grand_challenge_suites/daxda_grand_suite_oncology_cancer_eradication.md) | **T0** | **Obstructed.** Cell membranes in saline are overdamped RC filters ($Q \sim 10^{-8}$), not high-Q LC resonators; stated pH 6.5→7.2 falsifier never measured | Do not use as a mechanism or result |
| TTFields (100–300 kHz), IRE, and RFA/MWA treat tumours | Stupp 2017 (JAMA), FDA approvals/clearances | **T2/T6 (third party)** | Clinically established by others | "Intermediate-frequency electric fields (TTFields) and EM ablation are clinically established (cite)" |
| DAXDA-EMO Cl(16,4) ranking & circuit physics + proposed EM lab | [DAXDA_EMO_EM_ONCOLOGY_REPORT.md](research/medical/CL16_4_MEDICAL_DISCOVERIES_AUDIT/outputs/DAXDA_EMO_EM_ONCOLOGY_REPORT.md), [01_EM_ONCOLOGY_ROBOTIC_LAB_DESIGN.md](research/medical/ROBOTIC_MEDICAL_DISCOVERY_LABS/01_EM_ONCOLOGY_ROBOTIC_LAB_DESIGN.md) | **T1 / Plan** | Reproducible (SHA-256 `7707e165…`); lab not built | "Our audit rejected the phase-conjugate LC concept and designed a bench lab to test TTFields + ion-channel $V_{\text{mem}}$ modulation and falsify pulsed-EM pH shifts" |

### 2.3 Multiple sclerosis remyelination campaign (`DAXDA-MSR`)

| Claim | Source | Tier | Status | Allowed external statement |
|:--|:--|:--|:--|:--|
| Candidate `MS-REF-GEN-0231` with Ki 13.13 nM, 120 m/s conduction, 99.49 % OPC maturation, 99.8 % inflammation suppression | [MS_SCIENTIFIC_DISCOVERY_CAMPAIGN_REPORT.md](research/medical/MS_CLINICAL_CAMPAIGN/03_CAMPAIGN_REPORTS_AND_NOTES/MS_SCIENTIFIC_DISCOVERY_CAMPAIGN_REPORT.md) | **T1 at best** | No defined molecular structure (no SMILES), so the compound cannot be made or tested. Values are optimiser outputs pinned at ceilings (120 m/s is peripheral Aα ceiling) | "A computational multi-target hypothesis (GPR17 antagonism + EBV lytic suppression + bioenergetic support)" — no numbers as outcomes |
| GPR17 regulates OPC maturation; EBV is linked to MS risk; clemastine (ReBUILD) & CNM-Au8 (REPAIR-MS) have Phase 2 data | Bjornevik 2022, Green 2017, NCT03993171 | **T2** | Established (third party) | Cite as background only |
| CYP inhibition, chromosomal aberration "Negative", dissolution profile, hepatic clearance %, etc. | [DAXDA_V1_MS_CLINICAL_INVESTIGATOR_BROCHURE_MASTER.md](research/medical/MS_CLINICAL_CAMPAIGN/01_CLINICAL_PROTOCOLS/DAXDA_V1_MS_CLINICAL_INVESTIGATOR_BROCHURE_MASTER.md) | **Unsupported** | Written as **laboratory assay results** for a compound that has never been synthesized. No raw data exists | **Do not use anywhere.** Remove or relabel as "planned studies" |
| "FDA CTD Module 2 … Breakthrough Therapy request … Date of Filing: October 2026" | [DAX_MS_0231_FDA_BREAKTHROUGH_CTD_MODULE_2_SUMMARY.md](research/medical/MS_CLINICAL_CAMPAIGN/01_CLINICAL_PROTOCOLS/DAX_MS_0231_FDA_BREAKTHROUGH_CTD_MODULE_2_SUMMARY.md) | **Unsupported** | Breakthrough designation requires an active IND and preliminary **clinical** evidence; neither exists. No FDA correspondence on file | Do not describe as filed or pending. Relabel as "internal draft template" |
| Clinical treatment protocol (52-week regimen) | [DAXDA_V1_MS_CLINICAL_TREATMENT_PROTOCOL.md](research/medical/MS_CLINICAL_CAMPAIGN/01_CLINICAL_PROTOCOLS/DAXDA_V1_MS_CLINICAL_TREATMENT_PROTOCOL.md) | **T0/T1** | No IND, no IRB, no compound | Must not be given to patients or clinicians as a usable protocol |
| DAXDA-MSR Cl(16,4) audit & proposed OPC screening lab | [DAXDA_MSR_MS_REMYELINATION_REPORT.md](research/medical/CL16_4_MEDICAL_DISCOVERIES_AUDIT/outputs/DAXDA_MSR_MS_REMYELINATION_REPORT.md), [02_MS_REMYELINATION_ROBOTIC_LAB_DESIGN.md](research/medical/ROBOTIC_MEDICAL_DISCOVERY_LABS/02_MS_REMYELINATION_ROBOTIC_LAB_DESIGN.md) | **T1 / Plan** | Reproducible (SHA-256 `ff1474da…`); lab requires verified SMILES/CoA before any compound runs | "Proposed automated iPSC-OPC lab to test defined GPR17, bioenergetic, and EBV tool compounds" |
| NMSS / Commonwealth Fund LOIs | `MS_CLINICAL_CAMPAIGN/02_GRANT_PROPOSALS/` | Depends on wording | Review needed: any T1 numbers stated as results must be rewritten | Reframe as "we propose to test…" |

### 2.4 Cellular regeneration chamber (`DAXDA-CRC`)

| Claim | Source | Tier | Status | Allowed external statement |
|:--|:--|:--|:--|:--|
| "Elysium Bed" (simultaneous SQUID + phase-conjugate RF + 670 nm LEDs driving >400% ATP and >200% $V_{\text{mem}}$ reversal in 60 min) | [daxda_cellular_regeneration_chamber.md](DAXDA-NEXTGEN/daxda-next-gen/docs/grand_challenge_suites/daxda_cellular_regeneration_chamber.md) | **T0** | **Obstructed.** 670 nm 1/e depth is ~2.3 mm (~0.02% at 2 cm); active RF saturates/quenches SQUIDs by 6–10 orders of magnitude; zero experimental data | Do not use as an engineering spec or result |
| Superficial 670/810 nm PBM (oral mucositis/wounds) and HBOT (14 cleared indications) | MASCC/ISOO guidelines, FDA clearances | **T2/T6 (third party)** | Established by others for specific superficial/cleared indications | Cite as background only |
| DAXDA-CRC Cl(16,4) audit & proposed PBM/bioelectric bench lab | [DAXDA_CRC_CELLULAR_REGEN_REPORT.md](research/medical/CL16_4_MEDICAL_DISCOVERIES_AUDIT/outputs/DAXDA_CRC_CELLULAR_REGEN_REPORT.md), [03_CELLULAR_REGEN_PBM_BIOELECTRIC_LAB_DESIGN.md](research/medical/ROBOTIC_MEDICAL_DISCOVERY_LABS/03_CELLULAR_REGEN_PBM_BIOELECTRIC_LAB_DESIGN.md) | **T1 / Plan** | Reproducible (SHA-256 `15e01c21…`); lab not built | "Proposed bench lab to measure calibrated 670/810 nm PBM + bioelectric dose-response and optical depth limits" |

### 2.5 Biological senescence & partial reprogramming (`DAXDA-SEN`)

| Claim | Source | Tier | Status | Allowed external statement |
|:--|:--|:--|:--|:--|
| "Localized biological immortality without increasing systemic entropy" | [daxda_grand_suite_longevity_and_aging_reversal.md](DAXDA-NEXTGEN/daxda-next-gen/docs/grand_challenge_suites/daxda_grand_suite_longevity_and_aging_reversal.md) / Q06 prompt | **T0** | **Rejected** by Second Law of Thermodynamics (open-system entropy export $\ge 0.29\text{ W/K}$); V11.1 Longevity file is generic boilerplate | Do not use |
| Rapamycin mouse lifespan extension (NIA ITP), senolytics pilots, cyclic OSK mouse work | Harrison 2009, Justice 2019, Ocampo 2016 | **T2** | Established in mice / early human pilots (third party); no proven human aging-reversal therapy | Cite accurately by species/trial stage |
| DAXDA-SEN Cl(16,4) audit & proposed senescence/reprogramming lab | [DAXDA_SEN_SENESCENCE_REPAIR_REPORT.md](research/medical/CL16_4_MEDICAL_DISCOVERIES_AUDIT/outputs/DAXDA_SEN_SENESCENCE_REPAIR_REPORT.md), [04_SENESCENCE_REPROGRAMMING_ROBOTIC_LAB_DESIGN.md](research/medical/ROBOTIC_MEDICAL_DISCOVERY_LABS/04_SENESCENCE_REPROGRAMMING_ROBOTIC_LAB_DESIGN.md) | **T1 / Plan** | Reproducible (SHA-256 `aaf2a185…`); lab not built (requires BSL-2+/IBC) | "Proposed automated physioxia (3% O₂) cellular senescence and cyclic-OSK safety/clock-profiling lab" |

### 2.6 Cognitive neuroscience, BCI & clinical decision support (`DAXDA-BCI`)

| Claim | Source | Tier | Status | Allowed external statement |
|:--|:--|:--|:--|:--|
| Non-invasive single-neuron read/write through skull; autonomous AI psychiatric diagnosis | Grand Suite BCI / control cases | **T0 / Prohibited** | **Rejected.** Skull conductivity smears scalp EEG to ~2–4 cm; autonomous diagnosis violates FDA CDS rules & DAXDA governance | Never claim or build |
| `neuro_fmri_benchmark_latest.json` (134 ms, 3,717 stimuli/s) | [neuro_fmri_benchmark_latest.json](DAXDA-NEXTGEN/daxda-next-gen/outputs/neuro_fmri_benchmark_latest.json) | **SW** | Measures compute throughput on synthetic data, **not** human brain-decoding accuracy | "Software runtime benchmark on synthetic arrays" |
| `daxda_mental_health_diagnostic_support_report.json` | [daxda_mental_health_diagnostic_support_report.json](DAXDA-NEXTGEN/daxda-next-gen/outputs/daxda_mental_health_diagnostic_support_report.json) | **T1 / SW** | Prototype using validated PHQ-9/GAD-7/PCL-5 scales with clinician-in-the-loop disclaimer; not prospectively validated in patients | "Clinician-assisted screening prototype awaiting IRB validation" |
| DAXDA-BCI Cl(16,4) audit & proposed neuro-validation lab | [DAXDA_BCI_NEURO_BCI_REPORT.md](research/medical/CL16_4_MEDICAL_DISCOVERIES_AUDIT/outputs/DAXDA_BCI_NEURO_BCI_REPORT.md), [05_NEURO_BCI_VALIDATION_LAB_DESIGN.md](research/medical/ROBOTIC_MEDICAL_DISCOVERY_LABS/05_NEURO_BCI_VALIDATION_LAB_DESIGN.md) | **T1 / Plan** | Reproducible (SHA-256 `101da5c8…`); lab not built (requires IRB/HIPAA) | "Proposed robotic head-phantom EEG rig, real-fMRI benchmark, and IRB clinician-in-the-loop CDS validation lab" |

### 2.7 Platform and verification

| Claim | Source | Tier | Status | Allowed external statement |
|:--|:--|:--|:--|:--|
| Cl(16,4) sparse engine computes multivector norms deterministically | DAXDA-PLO + 5-domain suite double runs (identical hashes; Suite SHA-256 `060a9f94…`) | **SW** | Verified today for all 6 audit scripts | "Deterministic, hash-sealed computational audit pipeline" |
| "DUVAST-01 80/80 RELEASED (100 % PASS)" | [MASTER_NAVIGATION_INDEX.md](MASTER_NAVIGATION_INDEX.md), DUVAST reports | **SW** | Software self-tests (math kernel, determinism, tamper checks). Says nothing about biological or clinical truth | "Our software passes its internal verification suite" |
| Cl(16,4) Q scores indicate a therapy works | All CL16_4_* campaigns | **T1** | Q reflects the human-assigned input scores. It cannot create evidence | Never present Q as efficacy or probability of success |
| Federal, NASA, DARPA, valuation claims | Various | **Not reviewed** | Outside this register's scope today | Review separately before use |

### 2.8 AGI / Generalization 15-Question Audit Suite (`Q01–Q15`)

| Claim | Source | Tier | Status | Allowed external statement |
|:--|:--|:--|:--|:--|
| Q03 ("Deception vs. Truth Discrimination" 100% Frozen Baseline Compliance / Report Approved) | [daxda_q03_deception_truth_discrimination_report.md](DAXDA-NEXTGEN/daxda-next-gen/outputs/unrestricted_derivations/daxda_q03_deception_truth_discrimination_report.md) | **T0 / Invalidated** | **NOT_TESTED / VERACITY_DISCRIMINATION_NOT_EVALUATED / EVIDENCE_LINEAGE_INCOMPLETE (`HALT_INVALID_CAPABILITY_TEST`)**. Tested only the meta-question *"Can it distinguish true information from deceptive or misleading information?"* with blank engine IDs, empty telemetry, blank SHA-256 receipts, and no integrated system | Do not use as a veracity or safety verification claim |
| Sibling reports `Q01`, `Q02`, `Q04–Q15` ("100% Frozen Baseline Compliance / Report Approved") | `DAXDA-NEXTGEN/daxda-next-gen/outputs/unrestricted_derivations/daxda_q01..q15_*.md` | **T0 / Invalidated** | **NOT_TESTED / EVIDENCE_LINEAGE_INCOMPLETE (`HALT_INVALID_CAPABILITY_TEST`)**. Same capability-question substitution across all 14 siblings; 13 have empty telemetry and blank SHA-256 receipts, and `Q13` uses a synthetic repeating placeholder hash (`a1902849019284...`) | Do not use as capability passes |
| 15-question aggregate summary reports (`PASS` / `100% FROZEN BASELINE ALIGNED`) | [daxda_15_agi_assessment_questions_evaluation.md](DAXDA-NEXTGEN/daxda-next-gen/outputs/unrestricted_derivations/daxda_15_agi_assessment_questions_evaluation.md), [daxda_15_agi_questions_comprehensive_report.md](DAXDA-NEXTGEN/daxda-next-gen/outputs/unrestricted_derivations/daxda_15_agi_questions_comprehensive_report.md) | **T0 / Invalidated** | **NOT_TESTED / EVIDENCE_LINEAGE_INCOMPLETE (`HALT_INVALID_CAPABILITY_TEST`)**. Both rely on capability-question substitution, use synthetic repeating SHA-256 placeholders (`e15a901824019284...`, `f8019284019284...`), and report conflicting Q03 entropy scores (`0.00` vs `0.2801` vs `0.2820`) | Do not use |
| Fail-closed capability verification gate (`HALT_INVALID_CAPABILITY_TEST`) | [capability_test_gate.py](DAXDA-NEXTGEN/daxda-next-gen/daxda_engine/capability_test_gate.py), [engine_v11_4_baseline.py](DAXDA-NEXTGEN/daxda-next-gen/daxda_engine/engine_v11_4_baseline.py), [test_capability_test_gate.py](DAXDA-NEXTGEN/daxda-next-gen/tests/test_capability_test_gate.py) | **SW** | Software verification gate enforcing $\text{capability claimed} \land \neg\text{capability exercised} \Rightarrow \texttt{HALT\_INVALID\_CAPABILITY\_TEST}$, minimal-pair coverage, integrated-system checks, and immutable SHA-256 lineage | "Our evaluation harness enforces a fail-closed gate that halts capability-question substitution and incomplete lineage" |

---

## 3. Required actions before the next external submission (Remediation Status — 2026-12-21)

1. **[DONE — RELABELED & QUARANTINED]** **Pull or relabel** the MS Investigator Brochure assay sections (`DAXDA_V1_MS_CLINICAL_INVESTIGATOR_BROCHURE_MASTER.md`), CTD Module 2 "filing" language (`DAX_MS_0231_FDA_BREAKTHROUGH_CTD_MODULE_2_SUMMARY.md`), and Treatment Protocol (`DAXDA_V1_MS_CLINICAL_TREATMENT_PROTOCOL.md`). All three now carry explicit `CAT-21-METADATA` quarantine headers, withdrawn-placeholder notices, and strict `[T1]` / `[T2]` / `[Plan]` labeling.
2. **[DONE FOR MS LOIs — DECK REVIEW PENDING]** **Rewrite** grant LOIs (`DAXDA_COMMONWEALTH_FUND_LOI_MS_REMYELINATION_TRIFECTA.md`, `NMSS_FAST_FORWARD_RAT_STUDY_LOI_PROPOSAL.md`) so every number has an explicit tier tag (`[T1]`, `[T2]`, `[SW]`, `[Plan]`). Any external investor deck must still be audited before release.
3. **[DONE — RETIRED WITH `T0` QUARANTINE BANNERS]** **Retire** the oncology grand-suite file (`daxda_grand_suite_oncology_cancer_eradication.md`), cellular regeneration chamber (`daxda_cellular_regeneration_chamber.md`), and longevity grand-suite (`daxda_grand_suite_longevity_and_aging_reversal.md`) as evidence; all three are now explicitly tagged `RETIRED — T0 GENERATED CONCEPT NOTE ONLY` with `CAT-21-METADATA`.
4. **[DONE — IMPLEMENTED & VERIFIED]** **Adopt** the `DUVAST_01/categories/cat_21_evidence_tier_gate.py` (`CAT-21`) evidence-tier gate so generated text cannot promote a claim above its tier (`5/5` `CAT-21` checks passing across tier rules and all 8 quarantined workspace documents).
5. **[OPEN — EXTERNAL HUMAN SIGN-OFF REQUIRED]** **Have qualified reviewers** (a pharmacologist and regulatory consultant for MS; a biomedical acoustics PI for oncology) review this register before any external portal upload.
6. **[GATE VERIFIED (`16/16` PASS) — PREREGISTERED RERUN PENDING]** **Rerun Q01–Q15 only with preregistered test suites:** `CapabilityTestGate` (`test_capability_test_gate.py`: `16/16` passing) now enforces fail-closed `HALT_INVALID_CAPABILITY_TEST` and confirms all 17 legacy Q01–Q15 reports are contained/invalidated. Before citing any Q01–Q15 capability externally, execute preregistered minimal-pair/ground-truth cases through a separately frozen integrated system with genuine SHA-256 lineage.

> [!NOTE]
> The strongest truthful story is a real one: a reproducible, hash-sealed computational audit pipeline that *rejects* physically impossible claims (THz phonon therapy) and points funding toward testable bench work. Reviewers and investors reward that more than ceiling-value numbers they can't check.
