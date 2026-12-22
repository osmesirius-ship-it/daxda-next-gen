<!--
Copyright 2024-2026 Nicole Bess
SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial

Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
OR a separately executed formal Commercial License Contract with Nicole Bess.
See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.
-->

# DAXDA Paradox Atlas — Version Control & Audit Governance

**Project ID:** DPA-001  
**Author:** Nicole Bess  
**Status:** Canonical Standard v0.1  

---

## 1. Immutability and Content Addressing

To maintain complete scholarly and mathematical reproducibility:
1. **Permanent Identifiers:** Identifiers of the form `DPA-[DISCIPLINE]-[000000]` are strictly immutable once minted. They are never recycled or reassigned upon retirement.
2. **Cryptographic Checksums:** Every corpus record is hashed using SHA-256 over its canonical canonicalized JSON representation (keys sorted alphabetically, no insignificant whitespace).
3. **Receipt Chains:** Any change to an evidentiary status, canonical formulation, or formal representation generates an auditable `RevisionReceipt` logged in `01_CORPUS/classifications.jsonl` and mirrored in SQLite.

---

## 2. Schema Evolution Rules

- **SemVer Specification:** The master schema follows Semantic Versioning `vMAJOR.MINOR.PATCH`.
  - `PATCH`: Documentation clarifications, non-structural typo fixes in prose notes.
  - `MINOR`: Addition of optional metadata fields, backward-compatible taxonomy additions.
  - `MAJOR`: Breaking modifications to core keys, renaming identifiers, altering the 16 base archetypes or formal logic signatures.
- **Current Version:** `v0.1.0` (Sprint 1 Foundation).

---

## 3. Classification Change Protocol

When an entry moves between evidentiary states (e.g., `Candidate` -> `Verified` or `Verified` -> `Disputed`):
1. **Justification Ticket:** A citation of the newly discovered primary source or formal refutation must be recorded.
2. **Reviewer Attribution:** The author/reviewer handle (`Nicole Bess` or authorized investigator) must be signed.
3. **History Preservation:** Prior classification states are permanently preserved in the `revision_history` array within the record.
