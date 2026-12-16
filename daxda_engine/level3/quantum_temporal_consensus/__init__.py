# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA Next-Gen Multi-Agent Quantum Temporal Consensus Suite (Level 3 Domain 2)
==============================================================================
"""

from .ghz_router import (
    GHZStateRouter,
    MerminPseudoTelepathyEngine,
    MagicSquareGame,
    EntanglementTelemetry,
)
from .novikov_solver import (
    NovikovCausalLoopHarmonizer,
    TimelineBranch,
    NovikovFixedPointResult,
    ParadoxDivergenceTripwire,
)
from .byzantine_filter import (
    ByzantineEntanglementFilter,
    CHSHEvaluationResult,
    QuantumConsensusReceipt,
    TSIRELSON_BOUND,
    CLASSICAL_BELL_BOUND,
    MERMIN_QUANTUM_BOUND,
    MERMIN_CLASSICAL_BOUND,
)
from .consensus_engine import (
    QuantumTemporalConsensusEngine,
    MultiTimelineConsensusOutcome,
)

__all__ = [
    "GHZStateRouter",
    "MerminPseudoTelepathyEngine",
    "MagicSquareGame",
    "EntanglementTelemetry",
    "NovikovCausalLoopHarmonizer",
    "TimelineBranch",
    "NovikovFixedPointResult",
    "ParadoxDivergenceTripwire",
    "ByzantineEntanglementFilter",
    "CHSHEvaluationResult",
    "QuantumConsensusReceipt",
    "QuantumTemporalConsensusEngine",
    "MultiTimelineConsensusOutcome",
    "TSIRELSON_BOUND",
    "CLASSICAL_BELL_BOUND",
    "MERMIN_QUANTUM_BOUND",
    "MERMIN_CLASSICAL_BOUND",
]
