# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA Level 4 — Cl(128,32) Universal Topological Multivector Package
"""

from .multivector import Cl128_32Multivector
from .anyonic_braiding import (
    AnyonicBraidingEngine,
    TopologicalBraidReceipt,
)

# Alias for compatibility
AnyonicBraidCompiler = AnyonicBraidingEngine

__all__ = [
    "Cl128_32Multivector",
    "AnyonicBraidingEngine",
    "AnyonicBraidCompiler",
    "TopologicalBraidReceipt",
]
