# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

r"""
DAXDA Level 3: Temporal Steganography Detection Engine.
Implements Inter-Packet Arrival Time (IAT) telemetry, two-sample Kolmogorov-Smirnov test,
non-parametric Mann-Whitney U test, and subliminal covert timing trap containment.
"""

from .statistical_tests import (
    NonParametricStatsEngine,
    KSTestResult,
    MannWhitneyUResult,
)
from .modulation import (
    CovertTimingModulator,
    ModulatedPacketStream,
)
from .iat_analyzer import (
    CovertTimingChannelDetector,
    CovertTimingDetectionReport,
    SubliminalCovertTimingTrapTrigger,
)

__all__ = [
    "NonParametricStatsEngine",
    "KSTestResult",
    "MannWhitneyUResult",
    "CovertTimingModulator",
    "ModulatedPacketStream",
    "CovertTimingChannelDetector",
    "CovertTimingDetectionReport",
    "SubliminalCovertTimingTrapTrigger",
]
