<!--
Copyright 2024-2026 Nicole Bess
SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial

Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
OR a separately executed formal Commercial License Contract with Nicole Bess.
See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.
-->

# daxda-next-gen — Documentation Index

Welcome to the documentation hub for **`daxda-next-gen`**. All technical specifications, federal compliance dossiers, aerospace/defense proposals, independent audits, and architectural guides are organized below.

> **Start Here for Evaluators:** See **[`../MASTER_NAVIGATION_INDEX.md`](../MASTER_NAVIGATION_INDEX.md)** or run `python3 tools/daxda_nav.py status` from the repository root for guided walkthroughs.

---

## 1. Federal Compliance, Standards & Analog Mission Specs (`compliance/`)

- [`compliance/NASA_HERA_CHAPEA_ANALOG_CLIENT_SPECIFICATION.md`](compliance/NASA_HERA_CHAPEA_ANALOG_CLIENT_SPECIFICATION.md) — NASA HERA (45d) & CHAPEA (378d) analog mission telemetry, light-delay buffering, and `NASA-STD-3001` clinical firewall spec.
- [`compliance/DAXDA_FEDERAL_ENTITY_REGISTRATION_DOSSIER.md`](compliance/DAXDA_FEDERAL_ENTITY_REGISTRATION_DOSSIER.md) — SAM.gov UEI/CAGE (`AMERICAN MILESTONE INC` / `DAXDA AI, LLC`) federal registration dossier.
- [`compliance/FEDERAL_EFT_DISBURSEMENT_AUTHORIZATION_AGREEMENT.md`](compliance/FEDERAL_EFT_DISBURSEMENT_AUTHORIZATION_AGREEMENT.md) — Treasury EFT settlement routing and authorization agreement.
- [`compliance/DARPA_EPS_AND_GRANTS_GOV_AOR_DESIGNATION.md`](compliance/DARPA_EPS_AND_GRANTS_GOV_AOR_DESIGNATION.md) — Grants.gov & DARPA ePS Authorized Organization Representative (AOR) matrix.
- [`compliance/OHIO_SECRETARY_OF_STATE_AND_IRS_RECORDS_VERIFICATION.md`](compliance/OHIO_SECRETARY_OF_STATE_AND_IRS_RECORDS_VERIFICATION.md) — Corporate charter & tax verification records.
- [`compliance/NIST_AI_200_2_TEVV_ATHLON_PUBLIC_COMMENT_OCTOBER_2026.md`](compliance/NIST_AI_200_2_TEVV_ATHLON_PUBLIC_COMMENT_OCTOBER_2026.md) — Formal public comment on NIST AI 200-2 TEVV-Athlon.
- [`compliance/DAXDA_CAPITALIZATION_IP_AND_SOVEREIGN_ACQUISITION_SCHEDULE.md`](compliance/DAXDA_CAPITALIZATION_IP_AND_SOVEREIGN_ACQUISITION_SCHEDULE.md) — IP schedule and acquisition governance.

## 2. Space Academy Curriculum & Defense Proposals (`proposals/` & `curriculum/`)

- [`proposals/DAXDA_USSA_EO14423_CURRICULUM_PROPOSAL_MASTER.md`](proposals/DAXDA_USSA_EO14423_CURRICULUM_PROPOSAL_MASTER.md) — 4-year, 1,800 Mastery Point U.S. Space Academy B.S./M.S. curriculum (`USSA-100`–`USSA-403`).
- [`proposals/USSA_APST_RESEARCH_VALIDATION_AND_TEVV_SUBMISSION.md`](proposals/USSA_APST_RESEARCH_VALIDATION_AND_TEVV_SUBMISSION.md) — USSA APST research validation & TEVV track dossier.
- [`proposals/USSA_APEP_FEDERAL_ACQUISITION_AND_PILOT_SUBMISSION.md`](proposals/USSA_APEP_FEDERAL_ACQUISITION_AND_PILOT_SUBMISSION.md) — USSA APEP SAA/OTA pilot program submission.
- [`proposals/DARPA_QBIT_STAGE_A_PROPOSAL_MASTER.md`](proposals/DARPA_QBIT_STAGE_A_PROPOSAL_MASTER.md) — DARPA QBI Stage A quantum stabilizer decoding proposal.
- [`proposals/DARPA_QBIT_ATTACHMENT_A_SUMMARY_SLIDE.md`](proposals/DARPA_QBIT_ATTACHMENT_A_SUMMARY_SLIDE.md) — DARPA QBI Attachment A executive quad-chart summary.
- [`proposals/DARPA_BAA_AI_GOVERNANCE_PROPOSAL.md`](proposals/DARPA_BAA_AI_GOVERNANCE_PROPOSAL.md) — DARPA BAA neuro-symbolic AI governance technical proposal.
- [`curriculum/`](curriculum/) — Space Academy plain-English handbooks, syllabi & A/B/C worksheets:
  - [`curriculum/USSA_STUDENT_LESSON_HANDBOOK.html`](curriculum/USSA_STUDENT_LESSON_HANDBOOK.html) & [`.md`](curriculum/USSA_STUDENT_LESSON_HANDBOOK.md) — Cadet Spiral-Bound Lesson & A/B/C Lab Workbook (with Tactical Atlas Plates I–III).
  - [`curriculum/USSA_TEACHER_INSTRUCTOR_HANDBOOK.html`](curriculum/USSA_TEACHER_INSTRUCTOR_HANDBOOK.html) & [`.md`](curriculum/USSA_TEACHER_INSTRUCTOR_HANDBOOK.md) — Instructor Facilitation Guide & Form A/B/C Answer Keys.
  - [`curriculum/USSA_SYLLABI_AND_ABC_WORKSHEETS.md`](curriculum/USSA_SYLLABI_AND_ABC_WORKSHEETS.md) — Master 15-Course Syllabi & 45 Parallel Worksheet Matrix.
  - [`curriculum/USSA_100_UTSTAC_NICOLE_BESS_SPECIFICATION.md`](curriculum/USSA_100_UTSTAC_NICOLE_BESS_SPECIFICATION.md) — Freshman `USSA-100` UTSTAC specification.

## 3. Independent Technical, Mathematical & Physical Audits (`audits/`)

Critical, transparent engineering audits evaluating mathematical formalisms, sparse vs. dense representations, NASA calculation benchmarks, simulation boundaries, and reproduction logs:

- [`audits/NASA_VS_DAXDA_CALCULATION_BENCHMARK.md`](audits/NASA_VS_DAXDA_CALCULATION_BENCHMARK.md) — Head-to-head speed & manpower benchmark against standard NASA spaceflight kernels.
- [`audits/level3/LEVEL3_MATHEMATICAL_AUDIT.md`](audits/level3/LEVEL3_MATHEMATICAL_AUDIT.md) — Independent audit of $Cl(64,16)$ sparse bitmask algebra, Domain 5 Riemannian/QQ math, and formal proof checks.
- [`audits/level3/LEVEL3_PHYSICAL_EVIDENCE_AUDIT.md`](audits/level3/LEVEL3_PHYSICAL_EVIDENCE_AUDIT.md) — Audit distinguishing software models/simulations from physical hardware telemetry.
- [`audits/level3/LEVEL3_CLAIM_REGISTER.md`](audits/level3/LEVEL3_CLAIM_REGISTER.md) — Itemized claim verification register.
- [`audits/level3/LEVEL3_PAYOUT_EVIDENCE_GAPS.md`](audits/level3/LEVEL3_PAYOUT_EVIDENCE_GAPS.md) — Documented evidence gaps and remediation tracking.
- [`audits/level3/LEVEL3_REPRODUCTION_LOG.md`](audits/level3/LEVEL3_REPRODUCTION_LOG.md) — Deterministic test and benchmark reproduction log.

## 4. Engine Architecture & Subsystem Specifications

- [`architecture/`](architecture/) — Sovereign deployment spec, latency benchmark report, $Cl(16,4)$ zero-day analysis, and preregistrations.
- [`cl16_4/`](cl16_4/) & [`cl16_4_findings/`](cl16_4_findings/) — $Cl(16,4)$ algebra specifications and experimental findings.
- [`epistemic_horizon_cl16_4/README.md`](epistemic_horizon_cl16_4/README.md) & [`CL16_4_EPISTEMIC_HORIZON_COMPENDIUM.html`](epistemic_horizon_cl16_4/CL16_4_EPISTEMIC_HORIZON_COMPENDIUM.html) — 15 individual $Cl(16,4)$ epistemic-horizon & scientific audit reports (`Q01`–`Q15`).
- [`chrono/`](chrono/) — 4D/5D temporal coordinate specifications + [`chrono/GLOBAL_UNIVERSAL_CLOCK_SYNCHRONIZATION_DASHBOARD.html`](chrono/GLOBAL_UNIVERSAL_CLOCK_SYNCHRONIZATION_DASHBOARD.html) & [`.md`](chrono/GLOBAL_UNIVERSAL_CLOCK_SYNCHRONIZATION_REPORT.md) (6-Continent Universal Optical Clock Synchronization benchmark).
- [`containment/`](containment/) — Fail-closed containment gate architecture and adversarial test specs.
- [`da13_validator/`](da13_validator/) — DA13 distributed validator scoring & cluster specifications.
- [`unified/`](unified/), [`level2/`](level2/), [`level3/`](level3/) — Subsystem architecture guides across recursion levels.
- [`mmpibench/`](mmpibench/) — Psychometric & behavioral calibration benchmark docs.

## 5. Papers, Grand Challenges, Enterprise & Bounties

- [`papers/`](papers/) & [`grand_challenge_suites/`](grand_challenge_suites/) — Research manuscripts and V13/V14 grand challenge derivations.
- [`enterprise/`](enterprise/) & [`funding_outreach/`](funding_outreach/) — Enterprise deployment and grant/outreach briefs.
- [`bounties/`](bounties/) — Bounty specifications, submission packages, and evaluation summaries.
- [`crystals/CRYSTAL_ENERGY_AND_LIGHT_COMPENDIUM.html`](crystals/CRYSTAL_ENERGY_AND_LIGHT_COMPENDIUM.html) & [`.md`](crystals/CRYSTAL_ENERGY_AND_LIGHT_COMPENDIUM.md) — 32-Crystal Solid-State Physics, Conduction, Energy Harvesting & Coherent Light Encyclopedia (spanning all 7 Bravais crystal systems, 2–3 pages per crystal).
- [`archive/`](archive/) — Archived v10–v12 release documentation.
