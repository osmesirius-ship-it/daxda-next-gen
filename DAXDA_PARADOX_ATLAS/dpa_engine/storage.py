# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA Paradox Atlas (DPA) — Storage Engine v0.2 (Dual JSONL & SQLite)
=====================================================================
Author: Nicole Bess
Project: DPA-001
Status: Sprint 2 Hardened (Verified, Disputed & Rejected Persistence + FTS5)
"""

import json
import sqlite3
import pathlib
from typing import List, Dict, Any, Optional

try:
    from .models import (
        ParadoxRecord,
        SourceRecord,
        RejectedCandidateRecord,
        DisputedCandidateRecord,
        RevisionEntry,
    )
    from .fingerprint import generate_fingerprint, StructuralFingerprint
except ImportError:
    from models import (
        ParadoxRecord,
        SourceRecord,
        RejectedCandidateRecord,
        DisputedCandidateRecord,
        RevisionEntry,
    )
    from fingerprint import generate_fingerprint, StructuralFingerprint


class DPAStorageEngine:
    def __init__(self, base_dir: pathlib.Path):
        self.base_dir = base_dir
        self.corpus_dir = base_dir / "01_CORPUS"
        self.corpus_dir.mkdir(parents=True, exist_ok=True)

        self.paradoxes_file = self.corpus_dir / "paradoxes.jsonl"
        self.sources_file = self.corpus_dir / "sources.jsonl"
        self.classifications_file = self.corpus_dir / "classifications.jsonl"
        self.rejected_file = self.corpus_dir / "rejected_candidates.jsonl"
        self.disputed_file = self.corpus_dir / "disputed_candidates.jsonl"
        self.db_file = self.corpus_dir / "paradox_atlas.db"

    def init_sqlite_db(self):
        """Initializes relational schema and FTS5 full-text search index."""
        conn = sqlite3.connect(self.db_file)
        c = conn.cursor()

        # 1. Paradoxes table
        c.execute("""
            CREATE TABLE IF NOT EXISTS paradoxes (
                paradox_id TEXT PRIMARY KEY,
                canonical_name TEXT NOT NULL,
                aliases_json TEXT,
                record_type TEXT NOT NULL,
                discipline TEXT NOT NULL,
                originator TEXT,
                first_documented TEXT,
                original_formulation TEXT,
                assumptions_json TEXT,
                rules_json TEXT,
                formal_representation TEXT,
                conflict_signature TEXT,
                primary_archetype TEXT NOT NULL,
                secondary_archetypes_json TEXT,
                resolution_status TEXT,
                evidentiary_status TEXT NOT NULL,
                verified_by TEXT,
                verification_timestamp TEXT,
                attribution_confidence REAL,
                sha256_hash TEXT NOT NULL
            )
        """)

        # 2. Sources table
        c.execute("""
            CREATE TABLE IF NOT EXISTS sources (
                source_id TEXT PRIMARY KEY,
                paradox_id TEXT NOT NULL,
                tier INTEGER NOT NULL,
                author TEXT NOT NULL,
                editor_or_translator TEXT,
                title TEXT NOT NULL,
                publication_date TEXT,
                publisher_or_journal TEXT,
                volume_issue_pages TEXT,
                stable_id_or_url TEXT,
                source_type TEXT NOT NULL,
                claim_supported TEXT NOT NULL,
                original_quote_or_text TEXT,
                verification_status TEXT NOT NULL,
                verified_by TEXT,
                verification_timestamp TEXT,
                FOREIGN KEY (paradox_id) REFERENCES paradoxes(paradox_id)
            )
        """)

        # 3. Classifications / Audit history table
        c.execute("""
            CREATE TABLE IF NOT EXISTS classification_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                paradox_id TEXT NOT NULL,
                timestamp TEXT NOT NULL,
                changed_by TEXT NOT NULL,
                prior_status TEXT,
                new_status TEXT NOT NULL,
                reason TEXT NOT NULL,
                sha256_hash TEXT NOT NULL,
                FOREIGN KEY (paradox_id) REFERENCES paradoxes(paradox_id)
            )
        """)

        # 4. Rejected Candidates table
        c.execute("""
            CREATE TABLE IF NOT EXISTS rejected_candidates (
                candidate_id TEXT PRIMARY KEY,
                proposed_name TEXT NOT NULL,
                proposed_by TEXT NOT NULL,
                date_submitted TEXT NOT NULL,
                rejection_date TEXT NOT NULL,
                rejection_category TEXT NOT NULL,
                falsification_receipt TEXT NOT NULL,
                formal_refutation TEXT NOT NULL
            )
        """)

        # 5. Disputed Candidates table (Sprint 2 Independent Gate Quarantine)
        c.execute("""
            CREATE TABLE IF NOT EXISTS disputed_candidates (
                candidate_id TEXT PRIMARY KEY,
                paradox_id TEXT NOT NULL,
                canonical_name TEXT NOT NULL,
                discipline TEXT NOT NULL,
                attributed_originators TEXT NOT NULL,
                earliest_attestation TEXT NOT NULL,
                dispute_category TEXT NOT NULL,
                competing_accounts_json TEXT NOT NULL,
                formal_assessment TEXT NOT NULL,
                primary_sources_json TEXT NOT NULL,
                evidentiary_status TEXT NOT NULL,
                reviewed_by TEXT NOT NULL,
                review_timestamp TEXT NOT NULL
            )
        """)

        # 6. Structural Fingerprints table (v0.2 with consistency_regime, topology_mode, mechanism_hash)
        c.execute("""
            CREATE TABLE IF NOT EXISTS structural_fingerprints (
                paradox_id TEXT PRIMARY KEY,
                canonical_name TEXT NOT NULL,
                primary_archetype TEXT NOT NULL,
                consistency_regime TEXT NOT NULL DEFAULT 'UNKNOWN',
                contradiction_type TEXT NOT NULL,
                topology_mode TEXT NOT NULL DEFAULT 'STANDARD',
                has_self_reference INTEGER NOT NULL,
                has_infinite_cardinality_or_regress INTEGER NOT NULL,
                has_inductive_tolerance INTEGER NOT NULL,
                has_diachronic_mereology INTEGER NOT NULL,
                has_retrocausality INTEGER NOT NULL,
                has_observer_entropy_coupling INTEGER NOT NULL,
                has_asymmetric_conditioning INTEGER NOT NULL,
                has_strategic_payoff_inversion INTEGER NOT NULL,
                has_non_measurable_decomposition INTEGER NOT NULL,
                assumption_count INTEGER NOT NULL,
                rule_count INTEGER NOT NULL,
                mechanism_hash TEXT NOT NULL DEFAULT '',
                fingerprint_hash TEXT NOT NULL,
                FOREIGN KEY (paradox_id) REFERENCES paradoxes(paradox_id)
            )
        """)
        existing_cols = {row[1] for row in c.execute("PRAGMA table_info(structural_fingerprints)").fetchall()}
        for col_name, col_def in [
            ("consistency_regime", "TEXT NOT NULL DEFAULT 'UNKNOWN'"),
            ("topology_mode", "TEXT NOT NULL DEFAULT 'STANDARD'"),
            ("mechanism_hash", "TEXT NOT NULL DEFAULT ''"),
        ]:
            if col_name not in existing_cols:
                c.execute(f"ALTER TABLE structural_fingerprints ADD COLUMN {col_name} {col_def}")

        # 7. Full-Text Search (FTS5) virtual table
        c.execute("""
            CREATE VIRTUAL TABLE IF NOT EXISTS paradox_fts USING fts5(
                paradox_id,
                canonical_name,
                aliases_json,
                originator,
                original_formulation,
                formal_representation,
                conflict_signature,
                content='paradoxes',
                content_rowid='rowid'
            )
        """)

        conn.commit()
        conn.close()

    def save_paradoxes(self, records: List[ParadoxRecord]):
        """Writes records to JSONL, syncs classification logs, and mirrors to SQLite."""
        self.init_sqlite_db()
        conn = sqlite3.connect(self.db_file)
        c = conn.cursor()

        c.execute("DELETE FROM classification_history")
        classification_entries = []

        with open(self.paradoxes_file, "w", encoding="utf-8") as f:
            for r in records:
                d = r.to_dict()
                f.write(json.dumps(d, ensure_ascii=False) + "\n")

                sha = r.compute_sha256()
                c.execute("""
                    INSERT OR REPLACE INTO paradoxes (
                        paradox_id, canonical_name, aliases_json, record_type,
                        discipline, originator, first_documented, original_formulation,
                        assumptions_json, rules_json, formal_representation, conflict_signature,
                        primary_archetype, secondary_archetypes_json, resolution_status,
                        evidentiary_status, verified_by, verification_timestamp,
                        attribution_confidence, sha256_hash
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    r.paradox_id,
                    r.canonical_name,
                    json.dumps(r.aliases, ensure_ascii=False),
                    r.record_type,
                    r.discipline,
                    r.originator,
                    r.first_documented,
                    r.original_formulation,
                    json.dumps(r.assumptions, ensure_ascii=False),
                    json.dumps(r.rules, ensure_ascii=False),
                    r.formal_representation,
                    r.conflict_signature,
                    r.archetypes.get("primary", ""),
                    json.dumps(r.archetypes.get("secondary", []), ensure_ascii=False),
                    r.resolution_status,
                    r.verification.evidentiary_status,
                    r.verification.verified_by,
                    r.verification.verification_timestamp,
                    r.verification.attribution_confidence_score,
                    sha,
                ))

                for rev in r.revision_history:
                    classification_entries.append({
                        "paradox_id": r.paradox_id,
                        "primary_archetype": r.archetypes.get("primary", ""),
                        "timestamp": rev.timestamp,
                        "changed_by": rev.changed_by,
                        "prior_status": rev.prior_status,
                        "new_status": rev.new_status,
                        "reason": rev.reason,
                        "sha256_hash": sha,
                    })
                    c.execute("""
                        INSERT INTO classification_history (
                            paradox_id, timestamp, changed_by, prior_status, new_status, reason, sha256_hash
                        ) VALUES (?, ?, ?, ?, ?, ?, ?)
                    """, (
                        r.paradox_id, rev.timestamp, rev.changed_by,
                        rev.prior_status, rev.new_status, rev.reason, sha
                    ))

                fp = generate_fingerprint(r)
                c.execute("""
                    INSERT OR REPLACE INTO structural_fingerprints (
                        paradox_id, canonical_name, primary_archetype, consistency_regime,
                        contradiction_type, topology_mode,
                        has_self_reference, has_infinite_cardinality_or_regress,
                        has_inductive_tolerance, has_diachronic_mereology, has_retrocausality,
                        has_observer_entropy_coupling, has_asymmetric_conditioning,
                        has_strategic_payoff_inversion, has_non_measurable_decomposition,
                        assumption_count, rule_count, mechanism_hash, fingerprint_hash
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    fp.paradox_id, fp.canonical_name, fp.primary_archetype, fp.consistency_regime,
                    fp.contradiction_type, fp.topology_mode,
                    1 if fp.has_self_reference else 0,
                    1 if fp.has_infinite_cardinality_or_regress else 0,
                    1 if fp.has_inductive_tolerance else 0,
                    1 if fp.has_diachronic_mereology else 0,
                    1 if fp.has_retrocausality else 0,
                    1 if fp.has_observer_entropy_coupling else 0,
                    1 if fp.has_asymmetric_conditioning else 0,
                    1 if fp.has_strategic_payoff_inversion else 0,
                    1 if fp.has_non_measurable_decomposition else 0,
                    fp.assumption_count, fp.rule_count, fp.mechanism_hash, fp.fingerprint_hash
                ))

        with open(self.classifications_file, "w", encoding="utf-8") as cf:
            for entry in classification_entries:
                cf.write(json.dumps(entry, ensure_ascii=False) + "\n")

        c.execute("INSERT INTO paradox_fts(paradox_fts) VALUES('rebuild')")
        conn.commit()
        conn.close()

    def save_sources(self, sources: List[SourceRecord]):
        """Writes sources to JSONL and mirrors to SQLite."""
        self.init_sqlite_db()
        conn = sqlite3.connect(self.db_file)
        c = conn.cursor()

        with open(self.sources_file, "w", encoding="utf-8") as f:
            for s in sources:
                d = s.to_dict()
                f.write(json.dumps(d, ensure_ascii=False) + "\n")

                c.execute("""
                    INSERT OR REPLACE INTO sources (
                        source_id, paradox_id, tier, author, editor_or_translator,
                        title, publication_date, publisher_or_journal, volume_issue_pages,
                        stable_id_or_url, source_type, claim_supported, original_quote_or_text,
                        verification_status, verified_by, verification_timestamp
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    s.source_id, s.paradox_id, s.tier, s.author, s.editor_or_translator,
                    s.title, s.publication_date, s.publisher_or_journal, s.volume_issue_pages,
                    s.stable_id_or_url, s.source_type, s.claim_supported, s.original_quote_or_text,
                    s.verification_status, s.verified_by, s.verification_timestamp
                ))

        conn.commit()
        conn.close()

    def save_rejected(self, rejected: List[RejectedCandidateRecord]):
        """Writes rejected records to JSONL and mirrors to SQLite."""
        self.init_sqlite_db()
        conn = sqlite3.connect(self.db_file)
        c = conn.cursor()

        with open(self.rejected_file, "w", encoding="utf-8") as f:
            for r in rejected:
                d = r.to_dict()
                f.write(json.dumps(d, ensure_ascii=False) + "\n")

                c.execute("""
                    INSERT OR REPLACE INTO rejected_candidates (
                        candidate_id, proposed_name, proposed_by, date_submitted,
                        rejection_date, rejection_category, falsification_receipt, formal_refutation
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    r.candidate_id, r.proposed_name, r.proposed_by, r.date_submitted,
                    r.rejection_date, r.rejection_category, r.falsification_receipt, r.formal_refutation
                ))

        conn.commit()
        conn.close()

    def save_disputed(self, disputed: List[DisputedCandidateRecord]):
        """Writes disputed records to JSONL and mirrors to SQLite."""
        self.init_sqlite_db()
        conn = sqlite3.connect(self.db_file)
        c = conn.cursor()

        with open(self.disputed_file, "w", encoding="utf-8") as f:
            for d_rec in disputed:
                d = d_rec.to_dict()
                f.write(json.dumps(d, ensure_ascii=False) + "\n")

                c.execute("""
                    INSERT OR REPLACE INTO disputed_candidates (
                        candidate_id, paradox_id, canonical_name, discipline,
                        attributed_originators, earliest_attestation, dispute_category,
                        competing_accounts_json, formal_assessment, primary_sources_json,
                        evidentiary_status, reviewed_by, review_timestamp
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    d_rec.candidate_id, d_rec.paradox_id, d_rec.canonical_name, d_rec.discipline,
                    d_rec.attributed_originators, d_rec.earliest_attestation, d_rec.dispute_category,
                    json.dumps(d_rec.competing_accounts, ensure_ascii=False),
                    d_rec.formal_assessment,
                    json.dumps(d_rec.primary_sources_cited, ensure_ascii=False),
                    d_rec.evidentiary_status, d_rec.reviewed_by, d_rec.review_timestamp
                ))

        conn.commit()
        conn.close()

    def log_classification_change(self, paradox_id: str, changed_by: str, prior_status: str, new_status: str, reason: str, sha256_hash: str):
        """Appends revision receipt to classifications.jsonl and SQLite."""
        self.init_sqlite_db()
        import datetime
        ts = datetime.datetime.now(datetime.timezone.utc).isoformat()

        entry = {
            "paradox_id": paradox_id,
            "timestamp": ts,
            "changed_by": changed_by,
            "prior_status": prior_status,
            "new_status": new_status,
            "reason": reason,
            "sha256_hash": sha256_hash,
        }
        with open(self.classifications_file, "a", encoding="utf-8") as f:
            f.write(json.dumps(entry, ensure_ascii=False) + "\n")

        conn = sqlite3.connect(self.db_file)
        c = conn.cursor()
        c.execute("""
            INSERT INTO classification_history (paradox_id, timestamp, changed_by, prior_status, new_status, reason, sha256_hash)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (paradox_id, ts, changed_by, prior_status, new_status, reason, sha256_hash))
        conn.commit()
        conn.close()

    def load_paradoxes(self) -> List[ParadoxRecord]:
        records = []
        if not self.paradoxes_file.exists():
            return records
        with open(self.paradoxes_file, "r", encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    records.append(ParadoxRecord.from_dict(json.loads(line)))
        return records

    def load_sources(self) -> List[SourceRecord]:
        sources = []
        if not self.sources_file.exists():
            return sources
        with open(self.sources_file, "r", encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    sources.append(SourceRecord(**json.loads(line)))
        return sources

    def load_rejected(self) -> List[RejectedCandidateRecord]:
        rejected = []
        if not self.rejected_file.exists():
            return rejected
        with open(self.rejected_file, "r", encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    rejected.append(RejectedCandidateRecord(**json.loads(line)))
        return rejected

    def load_disputed(self) -> List[DisputedCandidateRecord]:
        disputed = []
        if not self.disputed_file.exists():
            return disputed
        with open(self.disputed_file, "r", encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    disputed.append(DisputedCandidateRecord(**json.loads(line)))
        return disputed
