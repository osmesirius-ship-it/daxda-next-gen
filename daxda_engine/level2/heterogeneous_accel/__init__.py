# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA Level 2 - Heterogeneous Hardware Acceleration & Arbitrage Package
=======================================================================

Multi-cloud heterogeneous hardware dispatch, spot arbitrage, Byzantine
fault tolerance, and cross-platform numerical parity for DAX validation.
"""

from .backends import (
    ComputeCapability,
    DeviceBackendType,
    DeviceTopology,
    HardwareDeviceInfo,
    MemoryArchitecture,
    ZeroCopyBuffer,
    auto_detect_local_devices,
    create_device_from_profile,
    HARDWARE_PROFILES,
)
from .arbitrage import (
    ByzantineFaultTolerance,
    CloudProvider,
    PreemptionEvent,
    PreemptionRecoveryEngine,
    SpotPriceSnapshot,
    SpotPricingOracle,
    TaskCheckpoint,
    ValidationVote,
    WorkerArbitrageManager,
)
from .scheduler import (
    DispatchResult,
    HeterogeneousClusterScheduler,
    SchedulingStrategy,
)

__all__ = [
    # Backends
    "ComputeCapability",
    "DeviceBackendType",
    "DeviceTopology",
    "HardwareDeviceInfo",
    "MemoryArchitecture",
    "ZeroCopyBuffer",
    "auto_detect_local_devices",
    "create_device_from_profile",
    "HARDWARE_PROFILES",
    # Arbitrage
    "ByzantineFaultTolerance",
    "CloudProvider",
    "PreemptionEvent",
    "PreemptionRecoveryEngine",
    "SpotPriceSnapshot",
    "SpotPricingOracle",
    "TaskCheckpoint",
    "ValidationVote",
    "WorkerArbitrageManager",
    # Scheduler
    "DispatchResult",
    "HeterogeneousClusterScheduler",
    "SchedulingStrategy",
]
