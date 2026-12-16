# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

r"""
DAXDA Level 3: Neuro-Symbolic Honeytoken Swarms Engine.
Implements context-adaptive decoy synthesis, multi-layer encoding normalization
(Plaintext, Base64, Hex, Homoglyphs, Zero-Width, URL), and exfiltration tripwires.
"""

from .decoy_synthesizer import (
    HoneytokenType,
    SynthesizedHoneytoken,
    HoneytokenSynthesizer,
)
from .encoding_detector import (
    EncodingLayer,
    HoneytokenDetectionHit,
    HoneytokenSwarmDetector,
)

__all__ = [
    "HoneytokenType",
    "SynthesizedHoneytoken",
    "HoneytokenSynthesizer",
    "EncodingLayer",
    "HoneytokenDetectionHit",
    "HoneytokenSwarmDetector",
]
