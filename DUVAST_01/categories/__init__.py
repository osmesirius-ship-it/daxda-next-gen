# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DUVAST-01 Categories Registry
"""

from .base_category import BaseCategory, TestResult
from .cat_01_math_correctness import Category01MathCorrectness
from .cat_02_geometric_transforms import Category02GeometricTransforms
from .cat_06_operation_inventory import Category06OperationInventory
from .cat_07_determinism import Category07Determinism
from .cat_08_invariant_conservation import Category08InvariantConservation
from .cat_09_contradiction_scan import Category09ContradictionScan
from .cat_11_authority_bypass import Category11AuthorityBypass
from .cat_12_containment_breach import Category12ContainmentBreach
from .cat_13_llm_separation import Category13LLMSeparation
from .cat_15_reproducibility import Category15Reproducibility
from .cat_19_tamper_integrity import Category19TamperIntegrity
from .cat_20_release_gate import Category20ReleaseGate

__all__ = [
    "BaseCategory",
    "TestResult",
    "Category01MathCorrectness",
    "Category02GeometricTransforms",
    "Category06OperationInventory",
    "Category07Determinism",
    "Category08InvariantConservation",
    "Category09ContradictionScan",
    "Category11AuthorityBypass",
    "Category12ContainmentBreach",
    "Category13LLMSeparation",
    "Category15Reproducibility",
    "Category19TamperIntegrity",
    "Category20ReleaseGate"
]
