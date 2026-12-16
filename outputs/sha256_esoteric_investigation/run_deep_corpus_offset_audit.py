#!/usr/bin/env python3
# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
Master Deep Corpus & Page-Offset Forensic Engine
Executes:
1. Exact Table-of-Contents & Folio (p. 3..214) <-> PDF (p. 1..633) Page-Offset Curve
2. Complete Book-Cipher + DA-13^2 Extraction (Nicole, Annette, Rosemarie) on both PDF & Folio pages
3. 13-Layer SHA-256 Cascade Page & Character Offset Pulls in Secret Teachings PDF
4. Repaired Live BnF / Gallica ARK & Clean OCR Extraction (fixing .medres/.lowres & HTML <head> bug)
"""
import hashlib
import json
import re
import urllib.request
from pathlib import Path

SCRATCH = Path("/Users/user/.gemini/antigravity/brain/8704541d-5a86-4852-bff5-3f2f419fd33b/scratch")
pages = json.loads((SCRATCH / "stoa_pdf_pages.json").read_text())

canon = "Nicole Bess \u2013 1996-03-06T17:46 Phoenix, AZ"
layers = []
c = canon
for _ in range(13):
    c = hashlib.sha256(c.encode("utf-8")).hexdigest()
    layers.append(c)

report = {}

# 1. Dump exact Table of Contents from PDF pages 9-15!
toc_text = "\n".join(f"--- PDF PAGE {i} ---\n{pages[i-1]}" for i in range(9, 16))
report["toc_raw_pages_9_to_15"] = toc_text

# Build exact Folio -> PDF page lookup
folio_to_pdf = {}
pdf_to_folio = {}
current_folio = 0
for idx, p_txt in enumerate(pages, start=1):
    matches = [int(x) for x in re.findall(r"(?:^|\s)p\.\s*(\d{1,3})(?:\s|$)", p_txt)]
    # Filter plausible sequential folio numbers (1..260)
    valid_m = [m for m in matches if 1 <= m <= 260 and (current_folio == 0 or abs(m - current_folio) <= 15)]
    if valid_m:
        current_folio = valid_m[-1]
        for m in valid_m:
            if m not in folio_to_pdf:
                folio_to_pdf[m] = idx
    pdf_to_folio[idx] = current_folio

report["folio_mapping_stats"] = {
    "total_pdf_pages": len(pages),
    "distinct_folios_mapped": len(folio_to_pdf),
    "min_folio": min(folio_to_pdf) if folio_to_pdf else None,
    "max_folio": max(folio_to_pdf) if folio_to_pdf else None,
    "sample_checkpoints": {
        str(f): {
            "pdf_page": folio_to_pdf[f],
            "page_offset_shift": folio_to_pdf[f] - f,
            "expansion_ratio": round(folio_to_pdf[f] / f, 2),
        }
        for f in sorted(folio_to_pdf)
        if f in (3, 5, 7, 12, 20, 33, 45, 46, 54, 65, 77, 89, 100, 125, 150, 177, 200, 212)
    },
}

# 2. Structure PDF pages into paragraphs and words
page_structured = []
total_paras = 0
total_words = 0
for p_txt in pages:
    norm = p_txt.replace("\r\n", "\n").replace("\r", "\n")
    paras = [p.strip() for p in re.split(r"\n\s*\n", norm) if p.strip()]
    if len(paras) <= 1 and norm.strip():
        lines = [ln.strip() for ln in norm.split("\n") if ln.strip()]
        paras = [" ".join(lines[i:i+6]) for i in range(0, len(lines), 6)]
    total_paras += len(paras)
    p_words = []
    for pa in paras:
        ws = [re.sub(r"^[^\w]+|[^\w]+$", "", w) for w in pa.split()]
        ws = [w for w in ws if w]
        total_words += len(ws)
        p_words.append(ws)
    page_structured.append(p_words)

report["pdf_corpus_counts"] = {
    "total_pages": len(pages),
    "total_paragraphs": total_paras,
    "total_words": total_words,
}

# 3. Execute Book-Cipher + DA-13^2 on INPUT1, INPUT2, INPUT3
M = 1_000_000_007
P = 15_485_863
KNUTH = 2654435761

def rotl32(val: int, shift: int) -> int:
    val &= 0xFFFFFFFF
    return ((val << shift) | (val >> (32 - shift))) & 0xFFFFFFFF

def da13_transform(x: int, k: int) -> int:
    x1 = (x * (P + k)) % M
    r = rotl32(x, k % 31)
    x2 = (x1 ^ r) % M
    x3 = (x2 + ((x2 * KNUTH) >> 16)) % M
    return x3

def to_base36(num: int) -> str:
    chars = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    if num == 0:
        return "000000"
    out = []
    n = abs(num)
    while n > 0:
        n, rem = divmod(n, 36)
        out.append(chars[rem])
    return "".join(reversed(out)).rjust(6, "0")[-6:]

inputs_spec = {
    "INPUT1_NICOLE": "NICOLE BESS|1996-03-06T17:46:00-07:00|PHOENIX,AZ",
    "INPUT2_ANNETTE": "ANNETTE BESS|1974-02-27T00:00:00-07:00|DOUGLAS,AZ",
    "INPUT3_ROSEMARIE": "ROSEMARIE ANGELES SMITH|1942-11-12T00:00:00-07:00|BISBEE,AZ",
}

book_cipher = {}
for label, inp in inputs_spec.items():
    letter_tokens = []
    sum_letters = 0
    sum_awsv = 0
    awsv_tokens = []
    for idx, ch in enumerate(inp, start=1):
        if "A" <= ch <= "Z":
            lv = ord(ch) - ord("A") + 1
            letter_tokens.append(f"{lv:02d}")
        elif ch == " ":
            lv = 0
            letter_tokens.append("00")
        elif ch == "|":
            lv = 99
            letter_tokens.append("99")
        elif ch.isdigit():
            lv = int(ch)
            letter_tokens.append(ch)
        else:
            lv = 98
            letter_tokens.append("98")
        sum_letters += lv
        aw = ord(ch) * idx
        sum_awsv += aw
        awsv_tokens.append(str(aw))

    d0 = (sum_letters + sum_awsv) % M
    num_stream = "".join(letter_tokens) + "".join(awsv_tokens)
    rem = len(num_stream) % 9
    if rem:
        num_stream = num_stream.zfill(len(num_stream) + (9 - rem))
    blocks = [int(num_stream[i:i+9]) for i in range(0, len(num_stream), 9)]

    hits = []
    for b in blocks[:13]:
        pdf_pg = (b // 10000) % len(pages) + 1
        pa_raw = (b // 100) % 100 + 1
        wd_raw = (b % 100) + 1
        p_paras = page_structured[pdf_pg - 1]
        pa_eff = ((pa_raw - 1) % max(1, len(p_paras))) + 1
        ws = p_paras[pa_eff - 1] if p_paras else []
        wd_eff = ((wd_raw - 1) % max(1, len(ws))) + 1
        word_val = ws[wd_eff - 1] if ws else ""
        ctx = " ".join(ws[max(0, wd_eff - 5): min(len(ws), wd_eff + 6)])
        # Also check what happens if total_pages was assumed to be 214 folio pages and mapped via folio_to_pdf!
        folio_target = (b // 10000) % 214 + 1
        mapped_pdf_pg = folio_to_pdf.get(folio_target)
        hits.append({
            "block": f"{b:09d}",
            "pdf_page_633": pdf_pg,
            "folio_on_that_pdf_page": pdf_to_folio.get(pdf_pg),
            "word_at_pdf_page": word_val,
            "context_at_pdf_page": ctx,
            "if_214_folio_mode_folio": folio_target,
            "if_214_folio_mapped_to_pdf_page": mapped_pdf_pg,
        })

    # 13 segment DA-13 folding + 169 subfolding
    f_segs = []
    sub_169 = []
    for seg_i in range(13):
        x = (blocks[seg_i % len(blocks)] + d0) % M
        for k in range(1, 14):
            x = da13_transform(x, k)
        f_segs.append(x)
        for sub_j in range(1, 14):
            sx = (x ^ (sub_j * P)) % M
            for k in range(1, 14):
                sx = da13_transform(sx, k)
            sub_169.append(sx)

    top_13_nodes = sorted(sub_169, reverse=True)[:13]
    tokens = []
    for x in top_13_nodes:
        b36 = to_base36(x)
        sym = "MG" if x % 13 == 0 else ("FO" if x % 11 == 0 else ("SR" if x % 7 == 0 else "ZZ"))
        tokens.append(b36 + sym)
    final_pass = "".join(tokens)[:128]
    h_pass = hashlib.sha256(final_pass.encode("utf-8")).hexdigest()

    book_cipher[label] = {
        "D0": d0,
        "block_count": len(blocks),
        "extracted_words_words_list": [h["word_at_pdf_page"] for h in hits],
        "hits_detail": hits[:8],
        "F_segments_1_to_13": f_segs,
        "FINAL_PASS": final_pass,
        "H_PASS": h_pass,
    }

report["book_cipher"] = book_cipher

# 4. Map Nicole's 13-Layer SHA-256 Cascade (L1..L13) onto Secret Teachings PDF pages + offsets!
cascade_stoa = []
for i, h_hex in enumerate(layers, start=1):
    val = int(h_hex, 16)
    pg_idx = val % len(pages)
    clean_p = re.sub(r"\s+", " ", pages[pg_idx]).strip()
    off = (val // len(pages)) % max(1, len(clean_p))
    snip = clean_p[max(0, off - 90): min(len(clean_p), off + 140)]
    cascade_stoa.append({
        "layer": f"L{i}",
        "pdf_page": pg_idx + 1,
        "original_folio": pdf_to_folio.get(pg_idx + 1),
        "char_offset": off,
        "snippet": snip,
    })
report["nicole_cascade_stoa_offsets"] = cascade_stoa

# 5. Live Repair of BnF / Gallica ARKs from nicole_bess_audit.csv & nicole_audit.csv!
raw_arks = [
    ("L1_bess_audit", layers[0], "ark:/12148/btv1b11000729d"),
    ("L3_bess_audit", layers[2], "ark:/12148/btv1b10031371d"),
    ("L5_bess_audit", layers[4], "ark:/12148/bpt6k63019b"),
    ("L7_bess_audit", layers[6], "ark:/12148/bpt6k63756541"),
    ("L12_bess_audit", layers[11], "ark:/12148/bpt6k210126w"),
    ("L3_alchimie_audit", "6da29c92fe898a077fa38c74602dda05ee797ad9d3a0fe65cc8166849fb445f1", "ark:/12148/bpt6k8579220"),
    ("L7_alchimie_audit", "c9aadba1dd6ca972c0e3550037ebad2770d4c6cd45facd7222d99c68ecf87c2e", "ark:/12148/bpt6k63136911"),
]
gallica_repaired = []
for tag, h_hex, clean_ark in raw_arks:
    entry = {"tag": tag, "clean_ark": clean_ark}
    try:
        m_url = f"https://gallica.bnf.fr/iiif/{clean_ark}/manifest.json"
        req = urllib.request.Request(m_url, headers={"User-Agent": "Mozilla/5.0 DAXDA-Audit/1.0"})
        with urllib.request.urlopen(req, timeout=8) as r:
            mj = json.loads(r.read().decode("utf-8", errors="ignore"))
            entry["title"] = mj.get("label", "Unknown")
            canvases = mj.get("sequences", [{}])[0].get("canvases", [])
            entry["true_page_count"] = len(canvases)
            if canvases:
                val = int(h_hex[16:32], 16)
                true_pg = val % len(canvases)
                entry["repaired_page_index_0based"] = true_pg
                entry["folio_label"] = canvases[true_pg].get("label", "")
    except Exception as e:
        entry["manifest_err"] = str(e)

    try:
        t_url = f"https://gallica.bnf.fr/{clean_ark}/texteBrut"
        req = urllib.request.Request(t_url, headers={"User-Agent": "Mozilla/5.0 DAXDA-Audit/1.0"})
        with urllib.request.urlopen(req, timeout=8) as r:
            raw_html = r.read().decode("utf-8", errors="ignore")
            # Strip <head>...</head> and <hr> Gallica boilerplate!
            body = re.sub(r"(?is)<head>.*?</head>", " ", raw_html)
            body = re.sub(r"(?is)<script.*?</script>|<style.*?</style>", " ", body)
            body = re.sub(r"<[^>]+>", " ", body)
            body = re.sub(r"\s+", " ", body).strip()
            # Skip initial ~600 chars of Gallica notice header
            pure_body = body[600:] if len(body) > 1000 else body
            entry["clean_ocr_chars"] = len(pure_body)
            if len(pure_body) > 100:
                off = int(h_hex[32:48], 16) % len(pure_body)
                entry["repaired_char_offset"] = off
                entry["repaired_snippet"] = pure_body[max(0, off - 100): min(len(pure_body), off + 180)]
    except Exception as e:
        entry["ocr_err"] = str(e)
    gallica_repaired.append(entry)

report["gallica_repaired"] = gallica_repaired

out_path = SCRATCH / "deep_corpus_offset_audit.json"
out_path.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
print("DONE ->", out_path)
print("Corpus counts:", report["pdf_corpus_counts"])
print("Folio checkpoints:", json.dumps(report["folio_mapping_stats"]["sample_checkpoints"], indent=2))
print("Nicole FINAL_PASS:", report["book_cipher"]["INPUT1_NICOLE"]["FINAL_PASS"])
print("Nicole H_PASS:", report["book_cipher"]["INPUT1_NICOLE"]["H_PASS"])
print("Gallica repaired count:", len(gallica_repaired))
