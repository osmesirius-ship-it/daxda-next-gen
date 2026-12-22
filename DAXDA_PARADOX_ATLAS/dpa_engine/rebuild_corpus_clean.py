# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA Paradox Atlas (DPA) — Clean 65-Record Corpus Reconstruction Utility
=========================================================================
Author: Nicole Bess
Project: DPA-001
Status: Sprint 2 Workstream D (Deterministic Clean Rebuild)
"""

import pathlib
import hashlib
import json
import sys

HERE = pathlib.Path(__file__).resolve().parent
BASE_DIR = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(BASE_DIR))

from populate_initial_corpus import build_corpus
from ingest_phase1_expansion import ingest_expansion
from ingest_sprint2_tranche import run_sprint2_ingestion
from storage import DPAStorageEngine
from fingerprint import generate_fingerprint


def clean_reconstruct_corpus(base_dir: pathlib.Path) -> dict:
    corpus_dir = base_dir / "01_CORPUS"
    for fname in [
        "paradox_atlas.db",
        "paradoxes.jsonl",
        "sources.jsonl",
        "classifications.jsonl",
        "rejected_candidates.jsonl",
        "disputed_candidates.jsonl",
    ]:
        fpath = corpus_dir / fname
        if fpath.exists():
            fpath.unlink()

    build_corpus(base_dir)
    ingest_expansion(base_dir)
    gate_summary = run_sprint2_ingestion(base_dir)

    storage = DPAStorageEngine(base_dir)
    paradoxes = storage.load_paradoxes()
    sources = storage.load_sources()
    disputed = storage.load_disputed()
    rejected = storage.load_rejected()

    corpus_hasher = hashlib.sha256()
    fp_hasher = hashlib.sha256()
    for p in paradoxes:
        corpus_hasher.update(p.compute_sha256().encode("utf-8"))
        fp_hasher.update(generate_fingerprint(p).fingerprint_hash.encode("utf-8"))

    # Synchronize catalog_100_v0.1.json & catalog_100_v0.2.json/.md
    update_research_catalog(base_dir, paradoxes, disputed)

    return {
        "verified_count": len(paradoxes),
        "sources_count": len(sources),
        "disputed_count": len(disputed),
        "rejected_count": len(rejected),
        "corpus_merkle_root": corpus_hasher.hexdigest(),
        "fingerprint_merkle_root": fp_hasher.hexdigest(),
        "gate_summary": gate_summary,
    }


def update_research_catalog(base_dir: pathlib.Path, paradoxes, disputed):
    idx_dir = base_dir / "06_PUBLICATION" / "indexes"
    cat_v01_path = idx_dir / "catalog_100_v0.1.json"
    cat = json.loads(cat_v01_path.read_text(encoding="utf-8"))

    verified_map = {p.paradox_id: p for p in paradoxes}
    disputed_map = {d.paradox_id: d for d in disputed}
    existing_cat_ids = {item["id"] for item in cat}

    for item in cat:
        pid = item["id"]
        if pid in verified_map:
            item["status"] = "Verified"
            item["archetype"] = verified_map[pid].archetypes.get("primary", item["archetype"])
            item["name"] = verified_map[pid].canonical_name
        elif pid in disputed_map:
            item["status"] = "Disputed"

    # Append newly minted Sprint 2 records (000101-000105) to extended catalog v0.2
    for p in paradoxes:
        if p.paradox_id not in existing_cat_ids:
            cat.append({
                "id": p.paradox_id,
                "name": p.canonical_name,
                "status": p.verification.evidentiary_status,
                "archetype": p.archetypes.get("primary", "ARCH-UNCLASSIFIED"),
            })

    cat_v02_json = idx_dir / "catalog_100_v0.2.json"
    cat_v02_md = idx_dir / "catalog_100_v0.2.md"
    cat_v01_md = idx_dir / "catalog_100_v0.1.md"

    with open(cat_v02_json, "w", encoding="utf-8") as f:
        json.dump(cat, f, indent=2, ensure_ascii=False)
    with open(cat_v01_path, "w", encoding="utf-8") as f:
        json.dump(cat, f, indent=2, ensure_ascii=False)

    verified_total = sum(1 for c in cat if c["status"] == "Verified")
    disputed_total = sum(1 for c in cat if c["status"] == "Disputed")
    cand_total = sum(1 for c in cat if c["status"] not in ("Verified", "Disputed"))

    md_lines = [
        "# DAXDA Paradox Atlas — Master Research Catalog (v0.2)",
        "",
        "**Author:** Nicole Bess  ",
        "**Project:** DPA-001  ",
        f"**Catalog Entries:** {len(cat)} ({verified_total} Verified | {disputed_total} Quarantined Disputed | {cand_total} Queued Candidates)  ",
        "",
        "| ID | Paradox Title | Research Domain | Primary Archetype | Current Status |",
        "|---|---|---|---|---|",
    ]
    for c in cat:
        disc = c["id"].split("-")[1]
        st = c["status"]
        st_fmt = f"**`{st}`**" if st == "Verified" else f"`{st}`"
        md_lines.append(f"| `{c['id']}` | **{c['name']}** | `{disc}` | `{c['archetype']}` | {st_fmt} |")

    md_text = "\n".join(md_lines) + "\n"
    cat_v02_md.write_text(md_text, encoding="utf-8")
    cat_v01_md.write_text(md_text, encoding="utf-8")


if __name__ == "__main__":
    summary = clean_reconstruct_corpus(BASE_DIR)
    print(json.dumps({k: v for k, v in summary.items() if k != "gate_summary"}, indent=2))
