#!/usr/bin/env python3
# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""Idempotently prepend a non-clinical disclaimer banner to clinical-looking markdown docs."""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
MARK = "<!-- DAXDA-DISCLAIMER -->"
BANNER = (MARK + "\n> **COMPUTATIONAL HYPOTHESIS / GENERATED CONCEPT — NOT CLINICAL DATA.**\n"
 "> Not reviewed by FDA, an IRB, or a clinician. Not a submitted or accepted regulatory document. "
 "No efficacy or safety claim herein is established. See EVIDENCE_STATUS_REGISTER.md (tiers T0/T1).\n\n")
FILES = [
 "research/medical/MS_CLINICAL_CAMPAIGN/01_CLINICAL_PROTOCOLS/*.md",
 "research/medical/MS_CLINICAL_CAMPAIGN/02_GRANT_PROPOSALS/*.md",
 "research/medical/MS_CLINICAL_CAMPAIGN/03_CAMPAIGN_REPORTS_AND_NOTES/*.md",
 "research/medical/ROBOTIC_MEDICAL_DISCOVERY_LABS/*.md",
]
n = 0
for pat in FILES:
    for p in sorted(ROOT.glob(pat)):
        t = p.read_text(encoding="utf-8")
        if MARK in t: continue
        p.write_text(BANNER + t, encoding="utf-8"); n += 1; print("bannered", p.relative_to(ROOT))
print(n, "files updated")
