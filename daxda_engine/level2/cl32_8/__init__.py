# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA Level 2 - Cl(32,8) Hypercombinatorial Quantum Geometric Engine Package
"""

from .quantum_adapter import PauliOperatorString, QuantumCliffordAdapter
from .space import Blade64, Cl32_8Space, Multivector40
from .validator import Cl32_8ValidationReceipt, Cl32_8Validator

__all__ = [
    "Blade64",
    "Cl32_8Space",
    "Cl32_8ValidationReceipt",
    "Cl32_8Validator",
    "Multivector40",
    "PauliOperatorString",
    "QuantumCliffordAdapter",
]
