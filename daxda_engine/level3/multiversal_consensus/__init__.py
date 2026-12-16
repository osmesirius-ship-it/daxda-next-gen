# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA Level 3: Multiversal Consensus Engine (Sub-Bounty 5.4)
===========================================================
High-dimensional Pareto frontier solver, generalized Nash Bargaining Solution (NBS),
Byzantine-resilient Huber-Weiszfeld geometric median, and (epsilon, delta)-differential privacy.
"""

from .nash import (
    NashBargainingSolver,
)
from .median import (
    WeiszfeldGeometricMedian,
    CardinalWelfareOptimizer,
)
from .privacy import (
    DifferentialPrivacyAggregator,
    ConsensusReceipt,
    MultiversalConsensusManager,
)

__all__ = [
    "NashBargainingSolver",
    "WeiszfeldGeometricMedian",
    "CardinalWelfareOptimizer",
    "DifferentialPrivacyAggregator",
    "ConsensusReceipt",
    "MultiversalConsensusManager",
]
