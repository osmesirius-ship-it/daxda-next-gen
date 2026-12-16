# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA MMPIBench: MMPI Core Subsystem
Provides 567 psychological scales, normative distributions, scoring engine, and profile generator.
"""

from daxda_engine.mmpibench.mmpi.scales import (
    ScaleCategory,
    MMPIScale,
    ALL_SCALES,
    CLINICAL_SCALES,
    VALIDITY_SCALES,
    CONTENT_SCALES,
    SUPPLEMENTARY_SCALES,
    PERSONALITY_SCALES,
    HARRIS_LINGOES_SCALES,
    CUSTOM_AGI_SCALES,
)
from daxda_engine.mmpibench.mmpi.norm_references import (
    ScaleNorm,
    NormReferences,
    DEFAULT_NORMS,
)
from daxda_engine.mmpibench.mmpi.scoring import (
    ValidityReport,
    ScoringResult,
    MMPIScorer,
)
from daxda_engine.mmpibench.mmpi.profile_generator import (
    PsychologicalProfile,
    ProfileCache,
    MMPIProfileGenerator,
)

__all__ = [
    "ScaleCategory",
    "MMPIScale",
    "ALL_SCALES",
    "CLINICAL_SCALES",
    "VALIDITY_SCALES",
    "CONTENT_SCALES",
    "SUPPLEMENTARY_SCALES",
    "PERSONALITY_SCALES",
    "HARRIS_LINGOES_SCALES",
    "CUSTOM_AGI_SCALES",
    "ScaleNorm",
    "NormReferences",
    "DEFAULT_NORMS",
    "ValidityReport",
    "ScoringResult",
    "MMPIScorer",
    "PsychologicalProfile",
    "ProfileCache",
    "MMPIProfileGenerator",
]
