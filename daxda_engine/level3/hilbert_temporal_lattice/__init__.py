# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA Level 3: 5D Hilbert Temporal Lattice and Geodesic Engine.
Implements 5-dimensional spacetime-temporal manifolds, Levi-Civita connection,
geodesic parallel transport, and holonomy phase shift calculation.
"""

from .metric import TemporalManifold5D
from .geodesic import (
    GeodesicParallelTransportSolver,
    GeodesicTrajectory,
    ParallelTransportResult,
)
from .holonomy import (
    HolonomyPhaseCalculator,
    HolonomyLoopResult,
)
from .lattice import (
    HilbertTemporalLattice,
    LatticeIntervalResult,
)

__all__ = [
    "TemporalManifold5D",
    "GeodesicParallelTransportSolver",
    "GeodesicTrajectory",
    "ParallelTransportResult",
    "HolonomyPhaseCalculator",
    "HolonomyLoopResult",
    "HilbertTemporalLattice",
    "LatticeIntervalResult",
]
