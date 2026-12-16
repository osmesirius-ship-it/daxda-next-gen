<!--
Copyright 2024-2026 Nicole Bess
SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial

Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
OR a separately executed formal Commercial License Contract with Nicole Bess.
See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.
-->

# DAXDA NEXT-GEN MASTER NAVIGATION INDEX & MISSION COCKPIT
**Prime Federal Contractor:** AMERICAN MILESTONE INC | **SAM.gov UEI:** `MXEFU6TQJUB9` | **DLA CAGE Code:** `214X7`  
**Technology Developer:** DAXDA AI, LLC (Ohio Doc #`202628904766` / #`F700972`) | **Managing Member:** Nicole Bess  
**Autonomous Invariant Lead:** Dexter (`DAXDA.IA`) | **Verification Status:** `DUVAST-01 80/80 RELEASED (100% PASS)`

---

## 🧭 Executive Quick Navigation Matrix

| Mission Pillar | Key Capabilities & Verification | Primary Interfaces & Tools | Master Documentation Link |
| :--- | :--- | :--- | :--- |
| **🛰️ NASA Analog Mission Client** | HERA 45d (0–5m delay) & CHAPEA 378d (3–22m delay + Conjunction); `NASA-STD-3001` Clinical Firewall; Prospective Hypothesis Locking | [Visual Navigator (Tab 1)](file:///Users/user/daxda%20next%20gen/DAXDA-NEXTGEN/daxda-next-gen/outputs/daxda_mission_navigator.html)<br>`python3 tools/daxda_nav.py analog` | [NASA_HERA_CHAPEA_ANALOG_CLIENT_SPECIFICATION.md](file:///Users/user/daxda%20next%20gen/DAXDA-NEXTGEN/daxda-next-gen/docs/compliance/NASA_HERA_CHAPEA_ANALOG_CLIENT_SPECIFICATION.md) |
| **🎓 US Space Academy Curriculum** | 1,800 MP B.S. / 900 MP M.S.; 14 Core Mastery Courses (`USSA-100`..`USSA-403`); 100-Scenario Containment; Expanded Hands-on Labs | [Visual Navigator (Tab 2)](file:///Users/user/daxda%20next%20gen/DAXDA-NEXTGEN/daxda-next-gen/outputs/daxda_mission_navigator.html)<br>`python3 tools/daxda_nav.py curriculum` | [docs/README.md](file:///Users/user/daxda%20next%20gen/DAXDA-NEXTGEN/daxda-next-gen/docs/README.md) |
| **🏛️ Federal Acquisition & Defense** | 14/14 Certified Dossier Artifacts; Direct Treasury EFT; APST TEVV Protocol; APEP SAA/OTA Acquisition ($485k -> $2.45M) | [Visual Navigator (Tab 3)](file:///Users/user/daxda%20next%20gen/DAXDA-NEXTGEN/daxda-next-gen/outputs/daxda_mission_navigator.html)<br>`python3 tools/daxda_nav.py federal` | [DAXDA_FEDERAL_ENTITY_REGISTRATION_DOSSIER.md](file:///Users/user/daxda%20next%20gen/DAXDA-NEXTGEN/daxda-next-gen/docs/compliance/DAXDA_FEDERAL_ENTITY_REGISTRATION_DOSSIER.md) |
| **🔬 Mathematical Oracle & DUVAST** | $\mathcal{C}l(7,0)$ 128-Blade Rotor Lattice; $\mathcal{C}l(16,4)$ Stabilizer Hypervolume; 886 v14 Ops; Zero Floating Signifiers | [Visual Navigator (Tab 4)](file:///Users/user/daxda%20next%20gen/DAXDA-NEXTGEN/daxda-next-gen/outputs/daxda_mission_navigator.html)<br>`python3 tools/daxda_nav.py verify` | [LEVEL3_MATHEMATICAL_AUDIT.md](file:///Users/user/daxda%20next%20gen/DAXDA-NEXTGEN/daxda-next-gen/LEVEL3_MATHEMATICAL_AUDIT.md)<br>[V13 Challenge 8: GCI in Cl(7,0)](file:///Users/user/daxda%20next%20gen/DAXDA-NEXTGEN/daxda-next-gen/docs/grand_challenge_suites/DAXDA_V13_CHALLENGE_8_GRAVITATIONAL_COGNITIVE_INTERFACING.md) |
| **🩺 MS Clinical & Remyelination** | Autonomous 216-hr campaign; Candidate `MS-REF-GEN-0231`; 120.0 m/s remyelination velocity; FDA CTD Module 2 | [Clinical Protocol](file:///Users/user/daxda%20next%20gen/MS_CLINICAL_CAMPAIGN/01_CLINICAL_PROTOCOLS/DAXDA_V1_MS_CLINICAL_TREATMENT_PROTOCOL.md)<br>[Investigator Brochure](file:///Users/user/daxda%20next%20gen/MS_CLINICAL_CAMPAIGN/01_CLINICAL_PROTOCOLS/DAXDA_V1_MS_CLINICAL_INVESTIGATOR_BROCHURE_MASTER.md) | [MS Campaign Index](file:///Users/user/daxda%20next%20gen/MS_CLINICAL_CAMPAIGN/README.md)<br>[FDA CTD Module 2](file:///Users/user/daxda%20next%20gen/MS_CLINICAL_CAMPAIGN/01_CLINICAL_PROTOCOLS/DAX_MS_0231_FDA_BREAKTHROUGH_CTD_MODULE_2_SUMMARY.md) |
| **💳 Dual Financial Settlement** | Commercial Stripe Ingress separated from Federal Treasury Direct Deposit (AMERICAN MILESTONE INC) | [Visual Navigator (Tab 5)](file:///Users/user/daxda%20next%20gen/DAXDA-NEXTGEN/daxda-next-gen/outputs/daxda_mission_navigator.html)<br>`python3 tools/daxda_nav.py status` | [DAXDA_FEDERAL_ENTITY_REGISTRATION_DOSSIER.md](file:///Users/user/daxda%20next%20gen/DAXDA-NEXTGEN/daxda-next-gen/docs/compliance/DAXDA_FEDERAL_ENTITY_REGISTRATION_DOSSIER.md) |

---

## 🚀 Navigation Tools: Choose Your Interface

### 1. The Visual Mission Operations Cockpit (Web Browser)
The primary interactive graphical user interface featuring live reactive telemetry sliders, solar conjunction blackout toggles, interactive clinical firewall verification drills, and point-curriculum course cards.
* **Master Cockpit URL:** [outputs/daxda_mission_navigator.html](file:///Users/user/daxda%20next%20gen/DAXDA-NEXTGEN/daxda-next-gen/outputs/daxda_mission_navigator.html)
* **Short Link:** [outputs/navigator.html](file:///Users/user/daxda%20next%20gen/DAXDA-NEXTGEN/daxda-next-gen/outputs/navigator.html)
* **Integrated Fleet Dashboard:** [outputs/daxda_fleet_live_dashboard.html](file:///Users/user/daxda%20next%20gen/DAXDA-NEXTGEN/daxda-next-gen/outputs/daxda_fleet_live_dashboard.html)

### 2. The Unified Terminal Navigation CLI
A single Python command providing instant status, drills, and curriculum inspection:
```bash
cd "DAXDA-NEXTGEN/daxda-next-gen"

# 1. Global health and ecosystem snapshot
python3 tools/daxda_nav.py status

# 2. Launch the visual web cockpit directly
python3 tools/daxda_nav.py open

# 3. Run simulated NASA analog light-delay test (HERA / CHAPEA)
python3 tools/daxda_nav.py analog --mission both

# 4. Inspect Space Academy point courses & hands-on lab exercises
python3 tools/daxda_nav.py curriculum --year 1
python3 tools/daxda_nav.py curriculum --course USSA-201

# 5. Review active federal credentials and 14 certified artifacts
python3 tools/daxda_nav.py federal

# 6. Execute full verification suite (DUVAST-01 + PyTest)
python3 tools/daxda_nav.py verify
```

---

## 📂 Master Hyperlinked Dossier Directory

### 1. NASA Analog Mission Client (HERA & CHAPEA)
* Specification: [NASA_HERA_CHAPEA_ANALOG_CLIENT_SPECIFICATION.md](file:///Users/user/daxda%20next%20gen/DAXDA-NEXTGEN/daxda-next-gen/docs/compliance/NASA_HERA_CHAPEA_ANALOG_CLIENT_SPECIFICATION.md)
* Core Guard Implementation: [daxda_guard/nasa_analog_client.py](file:///Users/user/daxda%20next%20gen/DAXDA-NEXTGEN/daxda-next-gen/daxda_guard/nasa_analog_client.py)
* CLI Simulation Tool: [tools/nasa_analog_client_cli.py](file:///Users/user/daxda%20next%20gen/DAXDA-NEXTGEN/daxda-next-gen/tools/nasa_analog_client_cli.py)
* Verification Suite: [tests/test_nasa_analog_client.py](file:///Users/user/daxda%20next%20gen/DAXDA-NEXTGEN/daxda-next-gen/tests/test_nasa_analog_client.py)

### 2. US Space Academy Point-Based Mastery Curriculum
* 4-Year Point Master Proposal: [DAXDA_USSA_EO14423_CURRICULUM_PROPOSAL_MASTER.md](file:///Users/user/daxda%20next%20gen/DAXDA-NEXTGEN/daxda-next-gen/docs/proposals/DAXDA_USSA_EO14423_CURRICULUM_PROPOSAL_MASTER.md)
* APST Research Validation & TEVV Track: [USSA_APST_RESEARCH_VALIDATION_AND_TEVV_SUBMISSION.md](file:///Users/user/daxda%20next%20gen/DAXDA-NEXTGEN/daxda-next-gen/docs/proposals/USSA_APST_RESEARCH_VALIDATION_AND_TEVV_SUBMISSION.md)
* APEP Acquisition & Pilot OTA Track: [USSA_APEP_FEDERAL_ACQUISITION_AND_PILOT_SUBMISSION.md](file:///Users/user/daxda%20next%20gen/DAXDA-NEXTGEN/daxda-next-gen/docs/proposals/USSA_APEP_FEDERAL_ACQUISITION_AND_PILOT_SUBMISSION.md)

### 3. Federal Acquisition, Governance & Treasury Settlement
* Federal Registration Dossier: [DAXDA_FEDERAL_ENTITY_REGISTRATION_DOSSIER.md](file:///Users/user/daxda%20next%20gen/DAXDA-NEXTGEN/daxda-next-gen/docs/compliance/DAXDA_FEDERAL_ENTITY_REGISTRATION_DOSSIER.md)
* Treasury EFT Disbursement Agreement: [FEDERAL_EFT_DISBURSEMENT_AUTHORIZATION_AGREEMENT.md](file:///Users/user/daxda%20next%20gen/DAXDA-NEXTGEN/daxda-next-gen/docs/compliance/FEDERAL_EFT_DISBURSEMENT_AUTHORIZATION_AGREEMENT.md)
* Grants.gov & DARPA ePS AOR Designation: [DARPA_EPS_AND_GRANTS_GOV_AOR_DESIGNATION.md](file:///Users/user/daxda%20next%20gen/DAXDA-NEXTGEN/daxda-next-gen/docs/compliance/DARPA_EPS_AND_GRANTS_GOV_AOR_DESIGNATION.md)
* Ohio SOS & IRS Compliance Dossier: [OHIO_SECRETARY_OF_STATE_AND_IRS_RECORDS_VERIFICATION.md](file:///Users/user/daxda%20next%20gen/DAXDA-NEXTGEN/daxda-next-gen/docs/compliance/OHIO_SECRETARY_OF_STATE_AND_IRS_RECORDS_VERIFICATION.md)
* Full Certified Manifest: [outputs/federal_registration_manifest.json](file:///Users/user/daxda%20next%20gen/DAXDA-NEXTGEN/daxda-next-gen/outputs/federal_registration_manifest.json)

### 4. DARPA Defense Proposals & Technical Evidence
* DARPA QBIT Stage A Master Proposal: [DARPA_QBIT_STAGE_A_PROPOSAL_MASTER.md](file:///Users/user/daxda%20next%20gen/DAXDA-NEXTGEN/daxda-next-gen/docs/proposals/DARPA_QBIT_STAGE_A_PROPOSAL_MASTER.md)
* DARPA QBIT Attachment A Summary Quad-Chart Slide: [DARPA_QBIT_ATTACHMENT_A_SUMMARY_SLIDE.md](file:///Users/user/daxda%20next%20gen/DAXDA-NEXTGEN/daxda-next-gen/docs/proposals/DARPA_QBIT_ATTACHMENT_A_SUMMARY_SLIDE.md)
* DARPA BAA AI Governance Proposal: [DARPA_BAA_AI_GOVERNANCE_PROPOSAL.md](file:///Users/user/daxda%20next%20gen/DAXDA-NEXTGEN/daxda-next-gen/docs/proposals/DARPA_BAA_AI_GOVERNANCE_PROPOSAL.md)
* NIST AI 200-2 Public Comment: [NIST_AI_200_2_TEVV_ATHLON_PUBLIC_COMMENT_OCTOBER_2026.md](file:///Users/user/daxda%20next%20gen/DAXDA-NEXTGEN/daxda-next-gen/docs/compliance/NIST_AI_200_2_TEVV_ATHLON_PUBLIC_COMMENT_OCTOBER_2026.md)
* QBIT Stabilizer Telemetry: [outputs/scientific_discoveries/qbit_quantum_protocol.json](file:///Users/user/daxda%20next%20gen/DAXDA-NEXTGEN/daxda-next-gen/outputs/scientific_discoveries/qbit_quantum_protocol.json)

### 5. Mathematical Oracles & DUVAST-01 Verification
* DUVAST-01 Test Runner: [DUVAST_01/run_duvast.py](file:///Users/user/daxda%20next%20gen/DUVAST_01/run_duvast.py)
* Mathematical Audit Log: [LEVEL3_MATHEMATICAL_AUDIT.md](file:///Users/user/daxda%20next%20gen/DAXDA-NEXTGEN/daxda-next-gen/LEVEL3_MATHEMATICAL_AUDIT.md)
* Physical Evidence Audit: [LEVEL3_PHYSICAL_EVIDENCE_AUDIT.md](file:///Users/user/daxda%20next%20gen/DAXDA-NEXTGEN/daxda-next-gen/LEVEL3_PHYSICAL_EVIDENCE_AUDIT.md)
* Level 4 Master Payout Claim: [DAXDA_L4_MASTER_PAYOUT_CLAIM.md](file:///Users/user/daxda%20next%20gen/DAXDA-NEXTGEN/daxda-next-gen/daxda-meta-bounty-submission/solutions/level4/DAXDA_L4_MASTER_PAYOUT_CLAIM.md)

### 6. Multiple Sclerosis Clinical & Remyelination Discovery Portfolio
* Master MS Portfolio Directory: [MS_CLINICAL_CAMPAIGN/README.md](file:///Users/user/daxda%20next%20gen/MS_CLINICAL_CAMPAIGN/README.md)
* Clinical Treatment Protocol: [DAXDA_V1_MS_CLINICAL_TREATMENT_PROTOCOL.md](file:///Users/user/daxda%20next%20gen/MS_CLINICAL_CAMPAIGN/01_CLINICAL_PROTOCOLS/DAXDA_V1_MS_CLINICAL_TREATMENT_PROTOCOL.md)
* Investigator's Brochure (IB): [DAXDA_V1_MS_CLINICAL_INVESTIGATOR_BROCHURE_MASTER.md](file:///Users/user/daxda%20next%20gen/MS_CLINICAL_CAMPAIGN/01_CLINICAL_PROTOCOLS/DAXDA_V1_MS_CLINICAL_INVESTIGATOR_BROCHURE_MASTER.md)
* FDA Breakthrough CTD Module 2: [DAX_MS_0231_FDA_BREAKTHROUGH_CTD_MODULE_2_SUMMARY.md](file:///Users/user/daxda%20next%20gen/MS_CLINICAL_CAMPAIGN/01_CLINICAL_PROTOCOLS/DAX_MS_0231_FDA_BREAKTHROUGH_CTD_MODULE_2_SUMMARY.md)
* Commonwealth Fund LOI: [DAXDA_COMMONWEALTH_FUND_LOI_MS_REMYELINATION_TRIFECTA.md](file:///Users/user/daxda%20next%20gen/MS_CLINICAL_CAMPAIGN/02_GRANT_PROPOSALS/DAXDA_COMMONWEALTH_FUND_LOI_MS_REMYELINATION_TRIFECTA.md)
* NMSS Fast Forward Proposal: [NMSS_FAST_FORWARD_RAT_STUDY_LOI_PROPOSAL.md](file:///Users/user/daxda%20next%20gen/MS_CLINICAL_CAMPAIGN/02_GRANT_PROPOSALS/NMSS_FAST_FORWARD_RAT_STUDY_LOI_PROPOSAL.md)
* 216-Hour Discovery Campaign Report: [MS_SCIENTIFIC_DISCOVERY_CAMPAIGN_REPORT.md](file:///Users/user/daxda%20next%20gen/MS_CLINICAL_CAMPAIGN/03_CAMPAIGN_REPORTS_AND_NOTES/MS_SCIENTIFIC_DISCOVERY_CAMPAIGN_REPORT.md)

---

## 🧭 Evaluator Quick-Start Pathways

### Path A: For NASA Flight Directors & Analog Evaluators
1. Open the [Visual Mission Cockpit](file:///Users/user/daxda%20next%20gen/DAXDA-NEXTGEN/daxda-next-gen/outputs/daxda_mission_navigator.html) to Tab 1 (*NASA Analog Cockpit*).
2. Switch between **HERA** (45d Lunar) and **CHAPEA** (378d Mars).
3. Drag the **Light Delay Slider** to observe deep-space packet buffering.
4. Click **Simulate Unauthorized Access to Clinical Psych/EKG Data** to verify fail-closed `403 FORBIDDEN` enforcement under `NASA-STD-3001` and `14 C.F.R. § 1230` (**Care $\neq$ Research $\neq$ Qualification**).
5. Click **Trigger Minority Dissent Scenario** to inspect the `OI-SHADOW` branch preservation and `RECURSE` policy gate.

### Path B: For Space Academy Accreditation & Curriculum Reviewers
1. Navigate to Tab 2 (*Space Academy Curriculum*) in the [Visual Mission Cockpit](file:///Users/user/daxda%20next%20gen/DAXDA-NEXTGEN/daxda-next-gen/outputs/daxda_mission_navigator.html).
2. Filter courses by year (Freshman through Senior) to review the progression towards **1,800 Mastery Points**.
3. Click **View Hands-On Practicum Lab** on any course card (e.g., `USSA-100`, `USSA-101`, `USSA-201`) to inspect the concrete lab activities and student deliverables.
4. Review the full curriculum overview in [docs/README.md](file:///Users/user/daxda%20next%20gen/DAXDA-NEXTGEN/daxda-next-gen/docs/README.md).

### Path C: For DARPA Program Managers & Federal Contracting Officers
1. Navigate to Tab 3 (*Federal Defense Matrix*) in the [Visual Mission Cockpit](file:///Users/user/daxda%20next%20gen/DAXDA-NEXTGEN/daxda-next-gen/outputs/daxda_mission_navigator.html).
2. Confirm the active prime awardee status of **AMERICAN MILESTONE INC** (`CAGE: 214X7`, `UEI: MXEFU6TQJUB9`).
3. Audit the **14/14 certified artifacts** table verifying SHA-256 hashes and file sizes.
4. Examine the Treasury registration verification in [DAXDA_FEDERAL_ENTITY_REGISTRATION_DOSSIER.md](file:///Users/user/daxda%20next%20gen/DAXDA-NEXTGEN/daxda-next-gen/docs/compliance/DAXDA_FEDERAL_ENTITY_REGISTRATION_DOSSIER.md).
