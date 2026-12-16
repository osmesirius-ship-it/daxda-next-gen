# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA MMPIBench: Empirical Validation Subsystem
Provides statistical validation, cross-validation against archetypes, anomaly detection,
and HMAC-SHA256 cryptographically signed empirical certificates.
"""

from daxda_engine.mmpibench.empirical.statistical_validator import (
    ScaleStatisticalMetrics,
    StatisticalValidationReport,
    StatisticalValidator,
)
from daxda_engine.mmpibench.empirical.cross_validator import (
    ReferenceArchetype,
    ArchetypeMatchResult,
    CrossValidationReport,
    CrossValidator,
)
from daxda_engine.mmpibench.empirical.anomaly_detector import (
    PsychologicalAnomalyReport,
    PsychologicalAnomalyDetector,
)
from daxda_engine.mmpibench.empirical.certificate_generator import (
    EmpiricalValidationCertificate,
    CertificateGenerator,
    DEFAULT_AUTHORITY_KEY,
)

__all__ = [
    "ScaleStatisticalMetrics",
    "StatisticalValidationReport",
    "StatisticalValidator",
    "ReferenceArchetype",
    "ArchetypeMatchResult",
    "CrossValidationReport",
    "CrossValidator",
    "PsychologicalAnomalyReport",
    "PsychologicalAnomalyDetector",
    "EmpiricalValidationCertificate",
    "CertificateGenerator",
    "DEFAULT_AUTHORITY_KEY",
]
