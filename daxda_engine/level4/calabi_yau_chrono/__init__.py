# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA Level 4 — 6D Calabi-Yau Temporal Manifold & CTC Novikov Package
"""

from .metric_solver import (
    CalabiYauMetricSolver,
    CalabiYau6DMetric,
    CalabiYauGeometryState,
)
from .novikov_ctc import (
    NovikovCTCSolver,
    NovikovCTCSolution,
)
from .holonomy_gate import (
    ChronoHolonomyGate,
    SU3HolonomyGate,
    ChronoHolonomyVerdict,
)

__all__ = [
    "CalabiYauMetricSolver",
    "CalabiYau6DMetric",
    "CalabiYauGeometryState",
    "NovikovCTCSolver",
    "NovikovCTCSolution",
    "ChronoHolonomyGate",
    "SU3HolonomyGate",
    "ChronoHolonomyVerdict",
]
