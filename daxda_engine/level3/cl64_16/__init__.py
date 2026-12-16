# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA Next-Gen Cl(64,16) Hypercombinatorial Package.
"""

from .multivector import Cl64_16Multivector
from .triality import SpinorManifoldDetector

__all__ = ["Cl64_16Multivector", "SpinorManifoldDetector"]
