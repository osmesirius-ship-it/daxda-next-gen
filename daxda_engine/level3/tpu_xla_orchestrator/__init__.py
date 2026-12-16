# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

r"""
DAXDA Level 3: TPU Pod XLA Orchestration Engine.
Implements 2D toroidal mesh interconnect modeling, automated SPMD sharding,
and XLA HLO compilation profiling across up to 256 TPU chips.
"""

from .torus_mesh import (
    TPU2DTorusMesh,
    CollectiveCommunicationResult,
    TPU_V4_LINK_BANDWIDTH_TBPS,
    TPU_INTERCONNECT_HOP_LATENCY_US,
)
from .spmd_sharding import (
    PartitionSpec,
    ShardGeometry,
    SPMDShardingOrchestrator,
)
from .hlo_compiler import (
    HLOExecutionProfile,
    XLAHLOCompiler,
)

__all__ = [
    "TPU2DTorusMesh",
    "CollectiveCommunicationResult",
    "TPU_V4_LINK_BANDWIDTH_TBPS",
    "TPU_INTERCONNECT_HOP_LATENCY_US",
    "PartitionSpec",
    "ShardGeometry",
    "SPMDShardingOrchestrator",
    "HLOExecutionProfile",
    "XLAHLOCompiler",
]
