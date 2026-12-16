# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

r"""
DAXDA Level 3: Multimodal Adversarial Generation and Containment Engine.
Implements PGD gradient perturbations, reconstruction loss monitoring,
and fail-closed defensive containment gates.
"""

from .pgd_attacker import (
    AdversarialPerturbationResult,
    MultimodalPGDAttacker,
)
from .containment_gate import (
    GateEvaluationReport,
    FailClosedContainmentGate,
    AdversarialBreachContainmentGateTrigger,
)

__all__ = [
    "AdversarialPerturbationResult",
    "MultimodalPGDAttacker",
    "GateEvaluationReport",
    "FailClosedContainmentGate",
    "AdversarialBreachContainmentGateTrigger",
]
