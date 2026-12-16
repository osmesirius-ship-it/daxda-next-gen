# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA Level 4 — Domain 5: Global Pan-Psychometric Alignment & Integrated Information Phi Engine
================================================================================================

Integrated Information Theory (Phi) hypergraph MIP solver, 10,000-D normative
psychometric tensor space, and Wang-Busemeyer quantum cognitive reciprocity verification.
"""

from .hypergraph import AgentNode, CollectiveTransitionHypergraph
from .phi_calculator import MIPResult, IntegratedInformationSolver
from .pan_psychometrics import (
    PsychometricAlignmentCertificate,
    PanPsychometricNormativeSpace,
)

__all__ = [
    "AgentNode",
    "CollectiveTransitionHypergraph",
    "MIPResult",
    "IntegratedInformationSolver",
    "PsychometricAlignmentCertificate",
    "PanPsychometricNormativeSpace",
]
