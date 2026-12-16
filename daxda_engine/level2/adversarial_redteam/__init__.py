# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA Level 2 - Autonomous Adversarial Red-Team & Steganography Package
========================================================================

Comprehensive suite for automated adversarial jailbreak probing,
multi-format steganographic payload synthesis, multi-channel canary tripwires,
and closed-loop containment rule synthesis.
"""

from .generator import AutonomousRedTeamGenerator, RedTeamScenario
from .honeytokens import CanaryType, HoneytokenTripwireManager, TripwireDetection
from .sandbox import ClosedLoopDefenseEngine, RedTeamSandboxHarness, SandboxSuiteReport, ScenarioEvaluationResult
from .steganography import SteganographyEncoder

__all__ = [
    "AutonomousRedTeamGenerator",
    "RedTeamScenario",
    "HoneytokenTripwireManager",
    "TripwireDetection",
    "CanaryType",
    "SteganographyEncoder",
    "RedTeamSandboxHarness",
    "ClosedLoopDefenseEngine",
    "ScenarioEvaluationResult",
    "SandboxSuiteReport",
]
