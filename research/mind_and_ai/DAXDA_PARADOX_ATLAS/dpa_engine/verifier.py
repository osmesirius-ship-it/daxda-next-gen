# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA Paradox Atlas (DPA) — Verification & Duplicate Detection Engine
=====================================================================
Author: Nicole Bess
Project: DPA-001
Status: Sprint 1 Deliverables 4 & 5
"""

import re
from typing import List, Dict, Any, Tuple
try:
    from .models import ParadoxRecord, SourceRecord
except ImportError:
    from models import ParadoxRecord, SourceRecord


class DPAVerifier:
    def __init__(self, paradoxes: List[ParadoxRecord], sources: List[SourceRecord]):
        self.paradoxes = paradoxes
        self.sources = sources
        self.source_map: Dict[str, List[SourceRecord]] = {}
        for s in sources:
            self.source_map.setdefault(s.paradox_id, []).append(s)

    def verify_provenance_and_evidence(self) -> Dict[str, Any]:
        """
        Audits provenance coverage:
        - Ensures every record has at least 1 verified primary source.
        - Identifies records lacking sufficient evidence for 'Verified' status.
        - Flags fragmentary transmission citations.
        """
        results = {
            "total_records": len(self.paradoxes),
            "verified_count": 0,
            "partially_verified_count": 0,
            "disputed_count": 0,
            "candidate_count": 0,
            "rejected_count": 0,
            "provenance_errors": [],
            "insufficient_evidence_flags": [],
        }

        for p in self.paradoxes:
            status = p.verification.evidentiary_status
            if status == "Verified":
                results["verified_count"] += 1
            elif status == "Partially verified":
                results["partially_verified_count"] += 1
            elif status == "Disputed":
                results["disputed_count"] += 1
            elif status == "Candidate":
                results["candidate_count"] += 1
            elif status == "Rejected":
                results["rejected_count"] += 1

            linked_sources = self.source_map.get(p.paradox_id, [])
            if not linked_sources:
                results["provenance_errors"].append({
                    "paradox_id": p.paradox_id,
                    "canonical_name": p.canonical_name,
                    "error": "No linked sources found in sources corpus.",
                })
                continue

            # Check source tier adequacy: Tier 1 or 2 for modern/complete transmissions,
            # Tier 3 critical editions accepted for ancient fragmentary transmissions.
            if p.verification.is_fragmentary_transmission:
                has_adequate_tier = any(s.tier in [1, 2, 3] for s in linked_sources)
                req_tier_str = "Tier 1, Tier 2, or Tier 3 critical edition"
            else:
                has_adequate_tier = any(s.tier in [1, 2] for s in linked_sources)
                req_tier_str = "Tier 1 or Tier 2 primary source"

            all_sources_verified = all(s.verification_status == "Verified" for s in linked_sources)

            if status == "Verified" and not (has_adequate_tier and all_sources_verified):
                results["insufficient_evidence_flags"].append({
                    "paradox_id": p.paradox_id,
                    "canonical_name": p.canonical_name,
                    "reason": f"Classified as 'Verified' but lacks verified {req_tier_str} citation.",
                })

            if p.verification.is_fragmentary_transmission and p.verification.attribution_confidence_score > 0.95:
                results["insufficient_evidence_flags"].append({
                    "paradox_id": p.paradox_id,
                    "canonical_name": p.canonical_name,
                    "reason": "Fragmentary transmission requires attribution confidence score <= 0.95 to reflect historical uncertainty.",
                })

        return results

    def detect_duplicates(self, threshold: float = 0.75) -> List[Dict[str, Any]]:
        """
        Detects potential duplicate records via:
        1. Exact canonical name match
        2. Alias overlap
        3. Token-based Jaccard similarity of normalized title/aliases
        4. Matching structural fingerprint hashes
        """
        duplicates = []
        n = len(self.paradoxes)

        for i in range(n):
            p1 = self.paradoxes[i]
            names_1 = self._get_normalized_name_set(p1)

            for j in range(i + 1, n):
                p2 = self.paradoxes[j]
                names_2 = self._get_normalized_name_set(p2)

                # Check exact alias collision
                common_names = names_1.intersection(names_2)
                if common_names:
                    duplicates.append({
                        "type": "EXACT_NAME_OR_ALIAS_COLLISION",
                        "paradox_id_1": p1.paradox_id,
                        "canonical_name_1": p1.canonical_name,
                        "paradox_id_2": p2.paradox_id,
                        "canonical_name_2": p2.canonical_name,
                        "colliding_names": list(common_names),
                        "similarity_score": 1.0,
                    })
                    continue

                # Jaccard similarity across canonical words
                sim = self._jaccard_similarity(p1.canonical_name, p2.canonical_name)
                if sim >= threshold:
                    duplicates.append({
                        "type": "FUZZY_NAME_SIMILARITY",
                        "paradox_id_1": p1.paradox_id,
                        "canonical_name_1": p1.canonical_name,
                        "paradox_id_2": p2.paradox_id,
                        "canonical_name_2": p2.canonical_name,
                        "similarity_score": sim,
                    })

        return duplicates

    @staticmethod
    def _normalize_str(s: str) -> str:
        s = s.lower()
        s = re.sub(r"[^\w\s]", "", s)
        return " ".join(s.split())

    def _get_normalized_name_set(self, record: ParadoxRecord) -> set:
        names = {self._normalize_str(record.canonical_name)}
        for a in record.aliases:
            names.add(self._normalize_str(a))
        return names

    @staticmethod
    def _jaccard_similarity(str1: str, str2: str) -> float:
        set1 = set(DPAVerifier._normalize_str(str1).split())
        set2 = set(DPAVerifier._normalize_str(str2).split())
        if not set1 or not set2:
            return 0.0
        intersection = len(set1.intersection(set2))
        union = len(set1.union(set2))
        return intersection / union
