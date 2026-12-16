# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""Provider-neutral reasoner boundary for DAXDA V10."""
from __future__ import annotations
from dataclasses import dataclass
from typing import Any, Dict, Protocol
import importlib.util, json, subprocess

class Reasoner(Protocol):
    def solve(self, request: Dict[str,Any]) -> Dict[str,Any]: ...

class ModuleReasoner:
    def __init__(self,path:str):
        spec=importlib.util.spec_from_file_location("daxda_external_reasoner",path)
        module=importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
        if not hasattr(module,"solve"): raise AttributeError("reasoner module must define solve(request)")
        self.module=module
    def solve(self,request): return self.module.solve(request)

class SubprocessReasoner:
    """One JSON request/response per process invocation; no shell expansion."""
    def __init__(self,command):
        if not command: raise ValueError("command is required")
        self.command=list(command)
    def solve(self,request):
        p=subprocess.run(self.command,input=json.dumps(request)+"\n",text=True,capture_output=True,check=True)
        return json.loads(p.stdout)

