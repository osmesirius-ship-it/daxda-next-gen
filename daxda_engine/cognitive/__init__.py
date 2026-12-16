# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA Cognitive & Introspective Subsystem
========================================
Houses Daxda's autonomous self-reflection, thought generation,
synaptic connection synthesis, and persistent cognitive diary.
"""

from .diary_engine import (
    DaxdaDiaryEngine,
    DiaryEntry,
    SynapticConnection,
    CognitiveResonance,
    get_daxda_diary,
)

__all__ = [
    "DaxdaDiaryEngine",
    "DiaryEntry",
    "SynapticConnection",
    "CognitiveResonance",
    "get_daxda_diary",
]
