# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA Paradox Atlas Engine Package v0.2
"""
from .models import (
    ParadoxRecord,
    SourceRecord,
    VerificationRecord,
    RejectedCandidateRecord,
    DisputedCandidateRecord,
    ValidationGateReceipt,
    RevisionEntry,
)
from .fingerprint import StructuralFingerprint, generate_fingerprint
from .equivalence import (
    compute_structural_similarity,
    predict_v01_exact_hash,
    predict_coarse_archetype,
    predict_v02_structural_mechanism,
    evaluate_against_ground_truth,
)
from .validation_gate import IndependentValidationGate
from .storage import DPAStorageEngine
from .verifier import DPAVerifier

__all__ = [
    "ParadoxRecord",
    "SourceRecord",
    "VerificationRecord",
    "RejectedCandidateRecord",
    "DisputedCandidateRecord",
    "ValidationGateReceipt",
    "RevisionEntry",
    "StructuralFingerprint",
    "generate_fingerprint",
    "compute_structural_similarity",
    "predict_v01_exact_hash",
    "predict_coarse_archetype",
    "predict_v02_structural_mechanism",
    "evaluate_against_ground_truth",
    "IndependentValidationGate",
    "DPAStorageEngine",
    "DPAVerifier",
]
