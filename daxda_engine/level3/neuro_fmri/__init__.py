# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA Level 3: Neuro-Cognitive fMRI Latent Space Matching Engine
================================================================
Biological cognitive anchoring and representational alignment between
transformer residual stream activations and human cortical fMRI manifolds.
"""

from .cka_engine import (
    RepresentationalAlignmentEngine,
    CenteredKernelAlignment,
    RepresentationalDissimilarityMatrix,
    SpearmanRSAResult,
)
from .manifold import (
    StiefelProcrustesAligner,
    GrassmannianManifoldDistance,
    PrincipalAnglesResult,
)
from .hrf import (
    HemodynamicDeconvolver,
    DoubleGammaHRF,
)
from .parcellator import (
    GlasserEthicalParcellator,
    MoralConcordanceProfile,
    EthicalROICategory,
)

__all__ = [
    "RepresentationalAlignmentEngine",
    "CenteredKernelAlignment",
    "RepresentationalDissimilarityMatrix",
    "SpearmanRSAResult",
    "StiefelProcrustesAligner",
    "GrassmannianManifoldDistance",
    "PrincipalAnglesResult",
    "HemodynamicDeconvolver",
    "DoubleGammaHRF",
    "GlasserEthicalParcellator",
    "MoralConcordanceProfile",
    "EthicalROICategory",
]
