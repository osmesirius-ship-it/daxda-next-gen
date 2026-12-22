#!/usr/bin/env python3
# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
Extracts all 633 pages of Manly P. Hall's 'The Secret Teachings of All Ages'
into a standalone JS bundle (corpus_secret_teachings.js) for the DA-13
Universal Encoder Dashboard.
"""
import hashlib
import json
import pathlib
import re
from pypdf import PdfReader

PDF_PATH = pathlib.Path("/Users/user/Downloads/sha256-main/secret_teachings_all_ages.pdf")
OUT_PATH = pathlib.Path(__file__).resolve().parent / "corpus_secret_teachings.js"

def main():
    raw_bytes = PDF_PATH.read_bytes()
    pdf_sha256 = hashlib.sha256(raw_bytes).hexdigest()
    reader = PdfReader(str(PDF_PATH))
    total_pages = len(reader.pages)

    pages = []
    folio_map = []
    last_folio = 1
    folio_re = re.compile(r"\bp\.\s*(\d{1,3})\b")

    for idx, page in enumerate(reader.pages):
        txt = page.extract_text() or ""
        # Normalize whitespace gently while preserving paragraph breaks
        txt = txt.replace("\r\n", "\n").replace("\r", "\n")
        pages.append(txt)

        matches = [int(m.group(1)) for m in folio_re.finditer(txt) if 1 <= int(m.group(1)) <= 245]
        if matches:
            # Prefer a folio number close to or advancing from last_folio
            candidates = [m for m in matches if m >= last_folio - 2 and m <= last_folio + 15]
            folio = candidates[0] if candidates else matches[0]
            last_folio = folio
        else:
            folio = last_folio
        folio_map.append(folio)

    payload = {
        "title": "The Secret Teachings of All Ages (Manly P. Hall, 1928 / Sacred-Texts 2004)",
        "sha256": pdf_sha256,
        "totalPages": total_pages,
        "pages": pages,
        "folioMap": folio_map,
    }

    js_content = "window.SECRET_TEACHINGS_CORPUS = " + json.dumps(payload, ensure_ascii=False) + ";\n"
    OUT_PATH.write_text(js_content, encoding="utf-8")

    # Quick deterministic verification on Nicole Bess Chain A L3
    seed = "Nicole Bess \u2013 1996-03-06T17:46 Phoenix, AZ"
    h = hashlib.sha256(seed.encode("utf-8")).hexdigest()
    for _ in range(2):
        h = hashlib.sha256(h.encode("utf-8")).hexdigest()
    val = int(h, 16)
    p_idx = (val % total_pages)
    ptxt = pages[p_idx]
    off = (val // total_pages) % max(1, len(ptxt))
    excerpt = ptxt[max(0, off - 80):min(len(ptxt), off + 160)].replace("\n", " ")

    print(f"PDF SHA-256 : {pdf_sha256}")
    print(f"Total Pages : {total_pages}")
    print(f"Bundle Size : {OUT_PATH.stat().st_size / 1_048_576:.2f} MB")
    print(f"Verify L3   : {h[:12]}... -> PDF p.{p_idx+1} (Folio ~{folio_map[p_idx]})")
    print(f"Excerpt     : {excerpt}")

if __name__ == "__main__":
    main()
