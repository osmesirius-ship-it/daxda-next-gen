# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DUVAST-01: DAXDA Universal Verification & Adversarial Stress Test Framework
"""

from .oracle import Cl7Oracle, MultivectorCl7, OracleVerificationResult
from .override_table import OverrideEngine, MANDATORY_INVARIANT_TABLE, CategoryEvaluation
from .state_machine import SessionStateMachine, SessionState
from .receipt import ReceiptEngine, PreRenderComputationalReceipt
from .operation_inventory import OperationInventory, GovernedOperation

__version__ = "1.0.0-hardened"
__all__ = [
    "Cl7Oracle",
    "MultivectorCl7",
    "OracleVerificationResult",
    "OverrideEngine",
    "MANDATORY_INVARIANT_TABLE",
    "CategoryEvaluation",
    "SessionStateMachine",
    "SessionState",
    "ReceiptEngine",
    "PreRenderComputationalReceipt",
    "OperationInventory",
    "GovernedOperation"
]
