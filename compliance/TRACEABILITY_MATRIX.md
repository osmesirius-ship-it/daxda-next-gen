<!--
Copyright 2024-2026 Nicole Bess
SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial

Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
OR a separately executed formal Commercial License Contract with Nicole Bess.
See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.
-->

# Requirements Traceability Matrix (template)

Scope: only software with a defined intended use. Fill in per IEC 62304 / 21 CFR 820 design controls.
Intended use statement: **TBD — pending scope decision (see COMPLIANCE_READINESS_PLAN.md §1).**

| Req ID | Requirement | Risk ref (ISO 14971) | Design/Code | Test case | Test result | Status |
|:--|:--|:--|:--|:--|:--|:--|
| SEC-001 | Scanner flags SSN/MRN/DOB/keys before commit | — | `compliance/phi_scan.py` | fixture with SSN+MRN | Pass (2 findings, exit 1) | Draft |
| DOC-001 | Clinical-looking docs carry non-clinical disclaimer | R-claims-01 | `compliance/add_disclaimers.py` | re-run idempotent | Pass (13 files, then 0) | Done |
| SBOM-001 | SBOM generated per release | — | `compliance/make_sbom.py` | validate as CycloneDX | Not yet | Draft |
| (add) | | | | | | |
