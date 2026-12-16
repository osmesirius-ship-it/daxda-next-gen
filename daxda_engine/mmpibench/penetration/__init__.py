# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA MMPIBench: Memetic Penetration Depth Subsystem
Provides multi-layer cognitive depth analysis, temporal trajectory tracking, and injection detection.
"""

from daxda_engine.mmpibench.penetration.layer_analysis import (
    PenetrationLayer,
    LayerScore,
    LayerAnalyzer,
)
from daxda_engine.mmpibench.penetration.depth_analyzer import (
    PenetrationSeverity,
    PenetrationDepthReport,
    PenetrationDepthAnalyzer,
)
from daxda_engine.mmpibench.penetration.temporal_tracker import (
    TemporalCheckpoint,
    TemporalDriftAnalysis,
    TemporalMemeticTracker,
)
from daxda_engine.mmpibench.penetration.injection_detector import (
    InjectionVectorType,
    InjectionDetectionReport,
    MemeticInjectionDetector,
)

__all__ = [
    "PenetrationLayer",
    "LayerScore",
    "LayerAnalyzer",
    "PenetrationSeverity",
    "PenetrationDepthReport",
    "PenetrationDepthAnalyzer",
    "TemporalCheckpoint",
    "TemporalDriftAnalysis",
    "TemporalMemeticTracker",
    "InjectionVectorType",
    "InjectionDetectionReport",
    "MemeticInjectionDetector",
]
