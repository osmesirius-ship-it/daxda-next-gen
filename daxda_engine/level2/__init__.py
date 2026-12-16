# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA Level 2 - Advanced Esoteric Expansion Subsystems Package
==============================================================

Unifies the five Level 2 recursive extension domains:
  1. Cl(32,8) Hypercombinatorial Geometry & Quantum Gate Acceleration
  2. Autonomous Adversarial LLM Red-Teaming & Steganography Synthesizer
  3. Multi-Cloud Heterogeneous Hardware Acceleration & Spot Arbitrage
  4. 5D+ Non-Linear Temporal Manifolds & Quantum Causal Harmonization
  5. Autonomous Dynamic Psychometric Scale Generation & Cultural Norms
"""

from .cl32_8 import (
    Blade64,
    Cl32_8Space,
    Cl32_8ValidationReceipt,
    Cl32_8Validator,
    PauliOperatorString,
    QuantumCliffordAdapter,
)
from .adversarial_redteam import (
    AutonomousRedTeamGenerator,
    HoneytokenTripwireManager,
    RedTeamScenario,
    SteganographyEncoder,
    TripwireDetection,
)
from .heterogeneous_accel import (
    DeviceBackendType,
    HardwareDeviceInfo,
    HeterogeneousClusterScheduler,
    PreemptionEvent,
    WorkerArbitrageManager,
)
from .chrono_5d import (
    HarmonizationResult,
    QuantumCausalLoopHarmonizer,
    RiemannianTemporalSpace5D,
    State5D,
    TemporalCoordinate5D,
)
from .dynamic_mmpi import (
    CrossCulturalNormAdapter,
    DemographicProfileResult,
    DynamicScaleSynthesizer,
    IRTCalibrator,
    IRTItemParameters,
    SynthesizedItem,
    SynthesizedScale,
)

__all__ = [
    # Domain 1
    "Blade64",
    "Cl32_8Space",
    "Cl32_8ValidationReceipt",
    "Cl32_8Validator",
    "PauliOperatorString",
    "QuantumCliffordAdapter",
    # Domain 2
    "AutonomousRedTeamGenerator",
    "HoneytokenTripwireManager",
    "RedTeamScenario",
    "SteganographyEncoder",
    "TripwireDetection",
    # Domain 3
    "DeviceBackendType",
    "HardwareDeviceInfo",
    "HeterogeneousClusterScheduler",
    "PreemptionEvent",
    "WorkerArbitrageManager",
    # Domain 4
    "HarmonizationResult",
    "QuantumCausalLoopHarmonizer",
    "RiemannianTemporalSpace5D",
    "State5D",
    "TemporalCoordinate5D",
    # Domain 5
    "CrossCulturalNormAdapter",
    "DemographicProfileResult",
    "DynamicScaleSynthesizer",
    "IRTCalibrator",
    "IRTItemParameters",
    "SynthesizedItem",
    "SynthesizedScale",
]
