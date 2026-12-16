# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
SOC Integration Package
"""

from .alerter import EnhancedSOCAlerter
from .escalation import EscalationPolicy
from .correlation import AlertCorrelator, CorrelatedIncident
from .notification_channels import (
    BaseNotificationChannel,
    SlackChannel,
    EmailChannel,
    PagerDutyChannel,
    WebhookChannel,
    DeliveryReceipt
)

__all__ = [
    "EnhancedSOCAlerter",
    "EscalationPolicy",
    "AlertCorrelator",
    "CorrelatedIncident",
    "BaseNotificationChannel",
    "SlackChannel",
    "EmailChannel",
    "PagerDutyChannel",
    "WebhookChannel",
    "DeliveryReceipt"
]
