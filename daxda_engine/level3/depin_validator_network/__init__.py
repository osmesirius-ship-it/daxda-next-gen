# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

r"""
DAXDA Level 3: DePIN Validator Network Engine.
Implements token staking, automated smart contract slashing for double-signing,
P2P gossip message routing, and cryptographic Merkle state receipts.
"""

from .staking_slashing import (
    SlashingInfraction,
    DePINValidatorNode,
    SlashingEvent,
    DePINStakingEngine,
)
from .p2p_gossip import (
    GossipMessage,
    P2PGossipNetwork,
)
from .receipt_verifier import (
    StateValidationReceipt,
    DePINReceiptVerifier,
)
from .depin_cluster_manager import (
    DePINClusterManager,
)

__all__ = [
    "SlashingInfraction",
    "DePINValidatorNode",
    "SlashingEvent",
    "DePINStakingEngine",
    "GossipMessage",
    "P2PGossipNetwork",
    "StateValidationReceipt",
    "DePINReceiptVerifier",
    "DePINClusterManager",
]
