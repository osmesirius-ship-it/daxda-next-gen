#!/bin/sh
# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

# Installs a git pre-commit hook running the PHI scan on staged files (requires `git init`).
set -e
ROOT=$(git rev-parse --show-toplevel)
cat > "$ROOT/.git/hooks/pre-commit" <<'H'
#!/bin/sh
ROOT=$(git rev-parse --show-toplevel)
git diff --cached --name-only --diff-filter=ACM | xargs python3 "$ROOT/compliance/phi_scan.py"
H
chmod +x "$ROOT/.git/hooks/pre-commit"; echo installed
