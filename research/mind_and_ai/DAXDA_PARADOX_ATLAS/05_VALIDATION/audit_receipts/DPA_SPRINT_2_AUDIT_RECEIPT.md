<!--
Copyright 2024-2026 Nicole Bess
SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial

Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
OR a separately executed formal Commercial License Contract with Nicole Bess.
See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.
-->

# DAXDA Paradox Atlas — Sprint 2 Acceptance & Audit Receipt

**Project ID:** DPA-001  
**Sprint:** Phase 1 Expansion — Tranche 2 (Target: 65 Verified Corpus Records)  
**Research Owner:** Nicole Bess  
**Audit Timestamp:** `2026-11-24T12:12:40Z`  
**Overall Verdict:** **`PASSED (14/14 TESTS PASSED)`**  
**Corpus SHA-256 Merkle Root:** `6f3bba283bab0f0abdbba8930bf8bc2f1c7496dc06cdb23eefd941599857f12f`  
**Fingerprint SHA-256 Merkle Root:** `00318bb00279c821575201ebb918fdd7455fea03cc5ad529d22e66e6c5647f7b`  
**Historical Sprint 1 Receipt Status:** `PRESERVED UNTOUCHED (DPA_SPRINT_1_AUDIT_RECEIPT.*)`  

---

## 1. Corpus & Independent Validation Gate Indicators

| Quality Indicator | Sprint 2 Target | Measured Value | Status |
|---|---|---|:---:|
| **Verified Corpus Records** | 65 | **65 verified** | **PASS** |
| **Primary Historical Sources** | $\ge 65$ | **76 sources (Tiers 1–3)** | **PASS** |
| **Quarantined Disputed Candidates** | Preserved w/ reasons | **2 documented (`DISP-001`, `DISP-002`)** | **PASS** |
| **Rejected Negative Controls** | Preserved w/ receipts | **5 rejected (`REJ-001`–`REJ-005`)** | **PASS** |
| **Held `ARCH-UNCLASSIFIED` Singletons** | Anti-force-fit enforced | **3 held (`Skolem`, `Carroll`, `Swampman`)** | **PASS** |
| **Duplicate / Alias Collision Rate** | $0.0\%$ | **0.0% (0 collisions across 65)** | **PASS** |
| **Clean Reconstruction Determinism** | Bit-for-bit identical | **Verified across zero-state rebuilds** | **PASS** |

## 2. Structural Equivalence Validation (`v0.2` vs. 100-Pair Ground Truth)

- **Total Pairwise Comparisons Executed:** $\binom{65}{2} = 2,080$
- **Independently Labeled Benchmark:** 100 pairs (18 Positive Isomorphisms, 82 Hard Negatives)
- **Confusion Matrix:** `TP = 16`, `FP = 1`, `TN = 81`, `FN = 2`
- **Precision:** **94.12%**
- **Recall:** **88.89%**
- **F1 Score:** **0.9143**
- **Hard-Negative False-Positive Rate:** **1.22%**

---
*Certified by the DAXDA Paradox Atlas Automated Governance & Validation Harness (v0.2).*
