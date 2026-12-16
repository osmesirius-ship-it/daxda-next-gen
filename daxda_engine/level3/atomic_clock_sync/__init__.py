# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

r"""
DAXDA Level 3: Strontium-87 Optical Lattice Atomic Clock Synchronization Engine.
Implements Sr-87 optical lattice standard simulation, overlapping Allan deviation,
and phase-locked loop synchronization with gravitational redshift compensation.
"""

from .sr87_standard import (
    SR87_CLOCK_TRANSITION_HZ,
    SPEED_OF_LIGHT_M_S,
    STANDARD_GRAVITY_M_S2,
    Sr87OpticalLatticeStandard,
    OpticalClockTelemetry,
)
from .allan_deviation import (
    AllanDeviationCalculator,
    AllanDeviationResult,
)
from .pll_synchronizer import (
    PhaseLockedOpticalSynchronizer,
    SynchronizationResult,
)

__all__ = [
    "SR87_CLOCK_TRANSITION_HZ",
    "SPEED_OF_LIGHT_M_S",
    "STANDARD_GRAVITY_M_S2",
    "Sr87OpticalLatticeStandard",
    "OpticalClockTelemetry",
    "AllanDeviationCalculator",
    "AllanDeviationResult",
    "PhaseLockedOpticalSynchronizer",
    "SynchronizationResult",
]
