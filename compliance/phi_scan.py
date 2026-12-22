#!/usr/bin/env python3
# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""Heuristic PHI/secret scanner (no deps). Usage: phi_scan.py [paths...]; exit 1 on findings.
Heuristic only: it reduces accidental PHI/secret commits, it does NOT guarantee de-identification."""
import re, sys, pathlib
PATTERNS = {
 "SSN": r"\b\d{3}-\d{2}-\d{4}\b",
 "MRN": r"\b(?:MRN|Medical Record(?: Number| No\.?)?)\s*[:#]?\s*\d{5,}\b",
 "DOB": r"\b(?:DOB|Date of Birth)\s*[:#]?\s*\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b",
 "Phone": r"\(?\b\d{3}\)?[-. ]\d{3}[-. ]\d{4}\b",
 "Email": r"\b[\w.+-]+@[\w-]+\.[\w.-]+\b",
 "AWS key": r"\bAKIA[0-9A-Z]{16}\b",
 "Private key": r"-----BEGIN (?:RSA |EC )?PRIVATE KEY-----",
 "API key": r"(?i)\b(?:api[_-]?key|secret|token)\s*[:=]\s*['\"][A-Za-z0-9_\-]{16,}['\"]",
}
SKIP_DIR = {".git",".pytest_cache","node_modules",".venv","__pycache__"}
SKIP_EXT = {".png",".jpg",".jpeg",".gif",".pdf",".zip",".pptx",".ico",".DS_Store",".pyc",".woff",".woff2"}
def files(args):
    for a in args or ["."]:
        p = pathlib.Path(a)
        it = [p] if p.is_file() else p.rglob("*")
        for f in it:
            if f.is_symlink() or not f.is_file(): continue
            if SKIP_DIR & set(f.parts) or f.suffix.lower() in SKIP_EXT: continue
            if f.stat().st_size > 5_000_000: continue
            yield f
bad = 0
for f in files(sys.argv[1:]):
    try: lines = f.read_text(encoding="utf-8").splitlines()
    except Exception: continue
    for i, l in enumerate(lines, 1):
        for name, rx in PATTERNS.items():
            if re.search(rx, l):
                print(f"{f}:{i}: {name}"); bad += 1
print(f"{bad} potential finding(s)"); sys.exit(1 if bad else 0)
