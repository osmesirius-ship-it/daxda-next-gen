# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

r"""
DAXDA Level 3: eBPF / LSM Kernel Syscall Sandbox Engine.
Implements C eBPF LSM probe source generation, tracepoint event evaluation,
and non-bypassable containment policies blocking network sockets and memory dumping.
"""

from .bpf_source_generator import (
    EBPFProgramConfig,
    EBPFSourceGenerator,
)
from .policy_engine import (
    SyscallType,
    SyscallEvent,
    SyscallVerdict,
    EBPFSandboxPolicyEngine,
    EBPFSandboxSecurityViolation,
)

__all__ = [
    "EBPFProgramConfig",
    "EBPFSourceGenerator",
    "SyscallType",
    "SyscallEvent",
    "SyscallVerdict",
    "EBPFSandboxPolicyEngine",
    "EBPFSandboxSecurityViolation",
]
