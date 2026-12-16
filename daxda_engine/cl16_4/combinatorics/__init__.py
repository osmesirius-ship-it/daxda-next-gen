# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""Combinatorial framework for Cl(16,4) space."""
from .cl_space import ClSpace
from .state_repr import ClState
from .constraints import ConstraintSystem

__all__ = ["ClSpace", "ClState", "ConstraintSystem"]
