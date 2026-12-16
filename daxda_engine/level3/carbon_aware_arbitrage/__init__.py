# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

r"""
DAXDA Level 3: Carbon-Aware Energy Arbitrage Engine.
Implements electricity grid Marginal Emissions Factor (MEF) telemetry ingestion,
spatial-temporal job scheduling, and > 65% carbon intensity reduction verification.
"""

from .grid_telemetry import (
    GridRegion,
    GridTelemetryFeed,
)
from .arbitrage_solver import (
    WorkloadJob,
    ScheduledAssignment,
    ArbitrageOptimizationResult,
    CarbonAwareArbitrageOptimizer,
)

__all__ = [
    "GridRegion",
    "GridTelemetryFeed",
    "WorkloadJob",
    "ScheduledAssignment",
    "ArbitrageOptimizationResult",
    "CarbonAwareArbitrageOptimizer",
]
