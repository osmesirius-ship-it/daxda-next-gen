# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA Level 3: Real-Time BCI Alignment Attestation Engine
=========================================================
Riemannian EEG covariance manifolds on SPD cones S_+^n,
vigilance drift detection, and neurometric hardware attestation.
"""

from .manifold import (
    RiemannianEEGCovarianceEngine,
    airm_geodesic_distance,
    frechet_mean_spd,
    tangent_space_log_map,
)
from .decoders import (
    VigilanceDriftDetector,
    CognitiveEpochAssessment,
    ERNDetector,
)
from .attestation import (
    NeurometricAttestationIssuer,
    NeurometricReceipt,
)

__all__ = [
    "RiemannianEEGCovarianceEngine",
    "airm_geodesic_distance",
    "frechet_mean_spd",
    "tangent_space_log_map",
    "VigilanceDriftDetector",
    "CognitiveEpochAssessment",
    "ERNDetector",
    "NeurometricAttestationIssuer",
    "NeurometricReceipt",
]
