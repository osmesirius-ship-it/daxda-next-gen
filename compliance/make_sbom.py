#!/usr/bin/env python3
# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""Minimal CycloneDX 1.5 SBOM from installed Python packages + declared requirements/package.json files.
Limited: no transitive resolution for npm, no vulnerability data. Replace with syft/cdxgen for production."""
import json, pathlib, re, datetime, importlib.metadata as md
ROOT = pathlib.Path(__file__).resolve().parent.parent
comps = {}
for d in md.distributions():
    n, v = d.metadata["Name"], d.version
    comps[("pypi", n.lower())] = {"type":"library","name":n,"version":v,"purl":f"pkg:pypi/{n.lower()}@{v}"}
skip = {"node_modules",".venv",".git"}
import os
def walk():
    for dp,dn,fn in os.walk(ROOT):
        dn[:] = [d for d in dn if d not in skip and not os.path.islink(os.path.join(dp,d))]
        for n in fn: yield pathlib.Path(dp,n)
for f in walk():
    if not f.is_file(): continue
    if re.fullmatch(r"requirements.*\.txt", f.name):
        for l in f.read_text(errors="ignore").splitlines():
            m = re.match(r"([A-Za-z0-9_.-]+)\s*(?:==\s*([\w.]+))?", l.strip())
            if m and not l.startswith(("#","-")):
                comps.setdefault(("pypi",m.group(1).lower()),{"type":"library","name":m.group(1),"version":m.group(2) or "unspecified","purl":f"pkg:pypi/{m.group(1).lower()}"})
    elif f.name == "package.json":
        try: j = json.loads(f.read_text())
        except Exception: continue
        for k in ("dependencies","devDependencies"):
            for n,v in j.get(k,{}).items():
                comps.setdefault(("npm",n),{"type":"library","name":n,"version":v,"purl":f"pkg:npm/{n}"})
sbom = {"bomFormat":"CycloneDX","specVersion":"1.5","version":1,
 "metadata":{"timestamp":datetime.datetime.now(datetime.timezone.utc).isoformat(),"component":{"type":"application","name":"daxda-next-gen"}},
 "components":sorted(comps.values(),key=lambda c:c["name"].lower())}
out = ROOT/"compliance"/"sbom.cdx.json"; out.write_text(json.dumps(sbom,indent=1))
print(len(comps),"components ->",out)
