<!--
Copyright 2024-2026 Nicole Bess
SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial

Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
OR a separately executed formal Commercial License Contract with Nicole Bess.
See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.
-->

# DAXDA Compliance Readiness Plan (HIPAA / FDA)

**Status: NOT compliant. This is a gap assessment and plan, not a certification.**
No software, document, or AI can make an organization "HIPAA compliant" or "FDA compliant". Compliance requires organizational processes, a qualified compliance/regulatory lead and legal counsel, and (for FDA) actual regulator interaction.

## 1. Threshold question: which rules apply?
| Question | If yes |
|:--|:--|
| Does DAXDA create/receive/store/transmit identifiable patient data on behalf of a provider, plan, or clearinghouse? | HIPAA applies (Business Associate). Otherwise HIPAA may not apply at all; state privacy law might. |
| Is any DAXDA output intended for diagnosis, treatment, or prevention of disease? | May be a medical device (SaMD) or drug-development activity → FDA applies. |
| Is it research/"computational hypothesis" only, with no clinical use claims? | FDA device rules likely do not apply, but **claims must stay within that scope**. |

## 2. Critical finding: claims
The repo contains materials (MS clinical protocols, "FDA Breakthrough CTD Module 2 Summary", investigator brochures, oncology "audit" folders) that present computational/generated output as clinical or regulatory documents.
Per the repo's own [EVIDENCE_STATUS_REGISTER.md](file:///Users/user/daxda%20next%20gen/EVIDENCE_STATUS_REGISTER.md), most content is Tier T0/T1 (generated narrative / computational hypothesis).
- Submitting these to FDA, grantors, or investors as evidence of efficacy risks **misbranding/false-claim and fraud exposure**. Fix this before any other compliance work.
- Action: label every such document "COMPUTATIONAL HYPOTHESIS – NOT CLINICAL DATA – NOT FDA SUBMITTED"; remove "FDA Breakthrough" language unless a real designation letter (T6) exists on file.

## 3. HIPAA workstream (only if PHI is handled)
| # | Control | Owner | Done |
|:--|:--|:--|:--|
| 1 | Appoint Privacy Officer and Security Officer | Exec | ☐ |
| 2 | Security Rule risk analysis (45 CFR 164.308(a)(1)) – documented | Security | ☐ |
| 3 | Inventory of PHI systems and data flows; **keep PHI out of this repo** | Eng | ☐ |
| 4 | Access control: unique IDs, MFA, least privilege, audit logs | Eng | ☐ |
| 5 | Encryption at rest/in transit (AES-256, TLS 1.2+); key management | Eng | ☐ |
| 6 | Audit logging + log review, retention 6 years for documentation | Eng | ☐ |
| 7 | Business Associate Agreements with every vendor touching PHI (cloud, LLM APIs, email) – no PHI to any LLM/vendor without a BAA | Legal | ☐ |
| 8 | Policies: privacy, breach notification, sanctions, minimum necessary, retention/disposal | Compliance | ☐ |
| 9 | Workforce training, annual | Compliance | ☐ |
| 10 | Incident response and breach notification (60-day rule) tested | Security | ☐ |
| 11 | Backup, disaster recovery, contingency plan tested | Eng | ☐ |
| 12 | Independent assessment (HITRUST / SOC 2 Type II + HIPAA mapping) | External | ☐ |

## 4. FDA workstream (scope-dependent)
**Software as a Medical Device path (21 CFR 820 / QMSR, 21 CFR 807, IEC 62304, ISO 14971, ISO 13485):**
1. Define intended use and indications; determine classification (510(k) / De Novo / PMA) with a regulatory consultant; request a Pre-Submission (Q-Sub) meeting.
2. Establish a Quality Management System: design controls, document control, CAPA, supplier controls.
3. Software lifecycle per IEC 62304; risk management per ISO 14971; cybersecurity per FDA premarket guidance (SBOM, threat model).
4. Clinical validation with real data under IRB oversight; AI/ML change control (PCCP) if the model learns.
5. Electronic records/signatures: 21 CFR Part 11 (audit trails, validated systems).

**Drug/therapeutic path (e.g., MS, oncology claims):** requires preclinical (GLP) work, IND, IRB, GCP trials. Computational ranking does not substitute. Evidence tiers T3→T5 in the register must be earned.

## 5. What can be done in the repo now (engineering)
- [ ] Add a PHI-exclusion pre-commit scan (secrets/PHI patterns) and a `.gitignore` for data dirs.
- [ ] Add audit-log, RBAC, encryption modules **only after** requirements above are defined.
- [ ] Add disclaimer banners to all clinical-looking documents (Section 2).
- [ ] Generate an SBOM (`syft`/`cyclonedx`) and dependency vulnerability scan.
- [ ] Add a traceability matrix (requirement → code → test) for any in-scope software.
- [ ] Put license/IP review of `.licenses` and third-party code in the QMS.

## 6. Realistic next steps
1. Decide scope (Section 1) with counsel.
2. Hire/contract a regulatory consultant and HIPAA compliance lead.
3. Complete Section 2 relabeling.
4. Run risk analysis, then build controls.
