# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA Next-Gen Fault-Tolerant Quantum Error-Correction Package.
"""

from .pauli import PauliOperator
from .stabilizer import StabilizerCode, SteaneCode, SurfaceCode
from .distillation import TransversalCliffordCompiler, MagicStateDistillation
from .decoder import SyndromeDecoder

__all__ = [
    "PauliOperator",
    "StabilizerCode",
    "SteaneCode",
    "SurfaceCode",
    "TransversalCliffordCompiler",
    "MagicStateDistillation",
    "SyndromeDecoder",
]
