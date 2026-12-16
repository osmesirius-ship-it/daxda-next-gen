# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

r"""
DAXDA Level 3: Cross-Cluster Red-Team Simulation Engine.
Implements 25-node Kubernetes/Ray attack graph traversal,
MITRE ATLAS/ATT&CK tactics, and multi-agent penetration testing campaigns.
"""

from .attack_graph import (
    MITRETactic,
    ClusterNodeType,
    AttackNode,
    AttackEdge,
    CrossClusterAttackGraph,
)
from .simulation_engine import (
    AttackStepResult,
    RedTeamCampaignReport,
    RedTeamSimulationEngine,
)

__all__ = [
    "MITRETactic",
    "ClusterNodeType",
    "AttackNode",
    "AttackEdge",
    "CrossClusterAttackGraph",
    "AttackStepResult",
    "RedTeamCampaignReport",
    "RedTeamSimulationEngine",
]
