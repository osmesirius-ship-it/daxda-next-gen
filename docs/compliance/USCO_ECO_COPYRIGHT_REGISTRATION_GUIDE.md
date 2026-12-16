<!--
Copyright 2024-2026 Nicole Bess
SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial

Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
OR a separately executed formal Commercial License Contract with Nicole Bess.
See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.
-->

# US COPYRIGHT OFFICE (eCO) REGISTRATION PREPARATION GUIDE
## DAXDA Ecosystem — Automated Source Code & Literary Work Filings
### Applicant & Author: Nicole Bess (DAXDA AI, LLC)

```
══════════════════════════════════════════════════════════════════════════════════════════════════
  UNITED STATES COPYRIGHT OFFICE (USCO) eCO REGISTRATION GUIDELINES
  Statutory Authority: 17 U.S.C. §§ 101, 102(a), 408, 411
  Filing Portal: https://eco.copyright.gov
  Author / Claimant: Nicole Bess (DAXDA AI, LLC)
══════════════════════════════════════════════════════════════════════════════════════════════════
```

Under Title 17 of the United States Code (17 U.S.C. § 102), **copyright protection subsists automatically** in original works of authorship from the moment they are created and fixed in a tangible medium of expression (e.g., written to disk, saved in git).

Registering with the **United States Copyright Office (USCO)** via the **eCO (Electronic Copyright Office)** system grants critical statutory benefits:
1. **Statutory Damages & Attorney's Fees** (17 U.S.C. § 504/505): Allows recovery of up to **$150,000 per willful infringement** without having to prove actual monetary loss.
2. **Right to File Infringement Lawsuits** (17 U.S.C. § 411): Mandatory prerequisite to filing an infringement suit in federal court (*Fourth Estate Public Benefit Corp. v. Wall-Street.com*).
3. **Prima Facie Presumption of Validity** (17 U.S.C. § 410(c)): Registration within 5 years of publication serves as prima facie evidence of copyright validity and ownership in court.

---

## 1. Works to Register (Recommended Filing Packages)

To comprehensively protect the DAXDA ecosystem, register under two standard USCO classifications:

### Package A: Computer Program (Literary Work — TX)
* **Title of Work**: *DAXDA Autonomous Decision Audit & Execution Engine (Core V14 & Geometric Kernels)*
* **Author / Claimant**: Nicole Bess / DAXDA AI, LLC
* **Nature of Authorship**: Computer program / source code (Python, TypeScript, Swift).
* **Deposit Material Requirement (37 C.F.R. § 202.20(c)(2)(vii))**:
  - The Copyright Office does not require (and advises against) uploading entire 100MB+ repositories.
  - **Standard Software Deposit Rule**: First 25 pages and last 25 pages of source code printed/exported as a PDF (50 pages total), with proprietary trade secret keys masked/redacted.

### Package B: Non-Dramatic Literary Work (TX)
* **Title of Work**: *Unified Theory of Space Travel & Communication & DAXDA Epistemological Treatises*
* **Author / Claimant**: Nicole Bess / DAXDA AI, LLC
* **Nature of Authorship**: Entire text, diagrams, compilation of scientific research, mathematical derivations, and curriculum frameworks.
* **Deposit Requirement**: Complete PDF document copies of the manuscripts.

---

## 2. Step-by-Step eCO Filing Process

1. **Log In to eCO Portal**:
   - Navigate to [https://eco.copyright.gov](https://eco.copyright.gov).
   - Log into or create your USCO user account.

2. **Start Standard Application**:
   - Click **"Register a New Work"** -> **"Standard Application"**.
   - **Type of Work**: Select **"Literary Work"** (used for both software code and books/manuscripts).

3. **Title & Publication Status**:
   - **Title**: Enter the official title (e.g., `DAXDA: Decision Audit & eXecution Domain Architecture V14 Core Engine`).
   - **Publication Status**: Select **"Unpublished"** (recommended if you have not made mass commercial boxed sales, or "Published" if openly released online).

4. **Author & Claimant**:
   - **Author**: Nicole Bess (Individual, or Work-for-Hire under DAXDA AI, LLC).
   - **Claimant**: Nicole Bess / DAXDA AI, LLC (Ohio Small Business Doc `#202628904766`).
   - **Address**: Your official corporate/business address.

5. **Limitation of Claim (Pre-existing Material)**:
   - If utilizing standard third-party libraries (e.g., NumPy, Three.js), state in *Material Excluded*: "Previously published open source third-party packages".
   - Under *New Material Included*: "Original computer code, mathematical algorithmic kernels, and architecture".

6. **Fee Payment & Deposit Upload**:
   - Standard online application fee: **$65** per work.
   - Pay via Pay.gov (Credit Card or ACH).
   - Upload deposit PDF (e.g., 50-page code extract or manuscript PDF).

---

## 3. Recommended Code Header for DAXDA Files

Place this comment block at the top of proprietary DAXDA source files:

```python
# -------------------------------------------------------------------------
# Copyright (c) 2024-2026 Nicole Bess. All Rights Reserved.
# Property of DAXDA AI, LLC (Ohio Doc #202628904766 / Filing #F700972).
#
# PROPRIETARY AND CONFIDENTIAL. Unauthorized copying, reverse engineering,
# distribution, or AI model training/distillation of this file via any medium
# is strictly prohibited without the express written permission of Nicole Bess.
# -------------------------------------------------------------------------
```
