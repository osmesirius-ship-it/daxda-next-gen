<!--
Copyright 2024-2026 Nicole Bess
SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial

Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
OR a separately executed formal Commercial License Contract with Nicole Bess.
See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.
-->

# Sender Checklist

Before sending a reviewer package:

- [ ] Insert all five original source artifacts into `SOURCE_FILES/`.
- [ ] Run `python verify_package.py`.
- [ ] Confirm all hashes show `MATCH`.
- [ ] Do not alter reviewer instructions.
- [ ] Assign a different package to each reviewer.
- [ ] Do not coach reviewers during the first run.
- [ ] Ask reviewers to return the complete package, not only screenshots.
- [ ] Preserve returned ZIPs unchanged.
- [ ] Compare results only after all three reviewers have submitted.
- [ ] Describe the outcome as reproducibility evidence, not independent validation.
