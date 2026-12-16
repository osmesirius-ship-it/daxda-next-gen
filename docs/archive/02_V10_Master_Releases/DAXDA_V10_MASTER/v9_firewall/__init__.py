# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""Frozen V9 firewall package.

The V9 source files are copied byte-for-byte from the stabilized candidate.
This package shim only makes the original absolute ``cl20`` import resolvable.
"""
from __future__ import annotations

import sys
from . import cl20 as _cl20

sys.modules.setdefault("cl20", _cl20)

