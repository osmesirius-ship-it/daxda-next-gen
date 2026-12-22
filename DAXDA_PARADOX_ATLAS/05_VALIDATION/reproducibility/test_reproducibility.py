# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA Paradox Atlas (DPA) — Reproducibility, Equivalence & Integrity Test Suite (Sprint 2)
==========================================================================================
Author: Nicole Bess
Project: DPA-001
Status: Sprint 2 Workstream C & D Validation Suite
"""

import unittest
import pathlib
import sys
import tempfile
import json

BASE_DIR = pathlib.Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(BASE_DIR))

from dpa_engine.storage import DPAStorageEngine
from dpa_engine.fingerprint import generate_fingerprint
from dpa_engine.equivalence import (
    predict_v01_exact_hash,
    predict_v02_structural_mechanism,
    evaluate_against_ground_truth,
)
from dpa_engine.verifier import DPAVerifier
from dpa_engine.models import ParadoxRecord, VerificationRecord


class TestDPAReproducibility(unittest.TestCase):
    def setUp(self):
        self.storage = DPAStorageEngine(BASE_DIR)
        self.paradoxes = self.storage.load_paradoxes()
        self.sources = self.storage.load_sources()
        self.disputed = self.storage.load_disputed()
        self.rejected = self.storage.load_rejected()

    def test_round_trip_export_import_fidelity(self):
        """Tests that all 65 verified, 76 source, 2 disputed, and 5 rejected records survive JSONL <-> SQLite round-trip."""
        with tempfile.TemporaryDirectory() as tmpdir:
            tmp_path = pathlib.Path(tmpdir)
            tmp_storage = DPAStorageEngine(tmp_path)

            tmp_storage.save_paradoxes(self.paradoxes)
            tmp_storage.save_sources(self.sources)
            tmp_storage.save_disputed(self.disputed)
            tmp_storage.save_rejected(self.rejected)

            reloaded_paradoxes = tmp_storage.load_paradoxes()
            reloaded_sources = tmp_storage.load_sources()
            reloaded_disputed = tmp_storage.load_disputed()
            reloaded_rejected = tmp_storage.load_rejected()

            self.assertEqual(len(self.paradoxes), len(reloaded_paradoxes))
            self.assertEqual(len(self.sources), len(reloaded_sources))
            self.assertEqual(len(self.disputed), len(reloaded_disputed))
            self.assertEqual(len(self.rejected), len(reloaded_rejected))

            for orig, reloaded in zip(self.paradoxes, reloaded_paradoxes):
                self.assertEqual(orig.compute_sha256(), reloaded.compute_sha256())
                self.assertEqual(orig.paradox_id, reloaded.paradox_id)
                self.assertEqual(orig.formal_representation, reloaded.formal_representation)

    def test_structural_fingerprint_deterministic_invariance(self):
        """Verifies that both fingerprint_hash and mechanism_hash are deterministic."""
        for p in self.paradoxes:
            fp1 = generate_fingerprint(p)
            fp2 = generate_fingerprint(p)
            self.assertEqual(fp1.fingerprint_hash, fp2.fingerprint_hash)
            self.assertEqual(fp1.mechanism_hash, fp2.mechanism_hash)
            self.assertEqual(fp1.topology_mode, fp2.topology_mode)
            self.assertEqual(fp1.consistency_regime, fp2.consistency_regime)

    def test_duplicate_detection_engine(self):
        """Verifies zero duplicate/alias collisions across all 65 records, and catches injected clones."""
        verifier = DPAVerifier(self.paradoxes, self.sources)
        dups = verifier.detect_duplicates()
        self.assertEqual(dups, [], f"Unexpected duplicates in 65-record corpus: {dups}")

        clone = ParadoxRecord(
            paradox_id="DPA-LOG-999999",
            canonical_name="The Liar Paradox",
            aliases=["Liar"],
            record_type="Logical paradox",
            discipline="LOG",
            originator="Clone Author",
            first_documented="2026",
            original_formulation="Clone formulation",
            assumptions=["Premise A"],
            rules=["Rule B"],
            formal_representation="lambda = false",
            conflict_signature="Self-negation",
            archetypes={"primary": "ARCH-01"},
            resolution_status="Open",
            sources=["SRC-LOG-000001-A"],
            verification=VerificationRecord(
                evidentiary_status="Candidate",
                verified_by="Tester",
                verification_timestamp="2026-11-24T00:00:00Z",
                verification_notes="Test clone",
            ),
        )
        detected_dups = DPAVerifier(self.paradoxes + [clone], self.sources).detect_duplicates()
        self.assertTrue(len(detected_dups) >= 1, "Duplicate detector failed to catch exact title collision.")

    def test_ground_truth_equivalence_precision_and_recall(self):
        """Workstream C: Verifies labeled benchmark has positive & negative pairs and v0.2 achieves strong Precision & Recall."""
        gt_path = BASE_DIR / "03_ANALYSIS" / "equivalence_tests" / "ground_truth_benchmark_v0.2.json"
        self.assertTrue(gt_path.exists(), "Ground-truth equivalence benchmark JSON missing.")
        gt_data = json.loads(gt_path.read_text(encoding="utf-8"))
        pairs = gt_data["pairs"]
        self.assertGreaterEqual(gt_data["positive_equivalent_pairs"], 15)
        self.assertGreaterEqual(gt_data["negative_non_equivalent_pairs"], 50)

        fp_map = {p.paradox_id: generate_fingerprint(p) for p in self.paradoxes}
        res_v01 = evaluate_against_ground_truth(fp_map, pairs, predict_v01_exact_hash, "v0.1")
        res_v02 = evaluate_against_ground_truth(fp_map, pairs, predict_v02_structural_mechanism, "v0.2")

        # v0.1 exact hash had 0% recall
        self.assertEqual(res_v01["metrics"]["recall"], 0.0)
        # v0.2 achieves meaningful precision and recall on non-trivial benchmark
        self.assertGreaterEqual(res_v02["metrics"]["precision"], 0.85)
        self.assertGreaterEqual(res_v02["metrics"]["recall"], 0.80)
        self.assertGreaterEqual(res_v02["metrics"]["f1_score"], 0.85)

    def test_constraint2_historical_receipts_preserved(self):
        """Constraint 2: Sprint 1 audit receipts and v0.1 taxonomy must remain preserved on disk."""
        s1_json = BASE_DIR / "05_VALIDATION" / "audit_receipts" / "DPA_SPRINT_1_AUDIT_RECEIPT.json"
        s1_md = BASE_DIR / "05_VALIDATION" / "audit_receipts" / "DPA_SPRINT_1_AUDIT_RECEIPT.md"
        v01_tax = BASE_DIR / "02_TAXONOMY" / "archetypes_v0.1.json"
        self.assertTrue(s1_json.exists(), "Historical DPA_SPRINT_1_AUDIT_RECEIPT.json was deleted!")
        self.assertTrue(s1_md.exists(), "Historical DPA_SPRINT_1_AUDIT_RECEIPT.md was deleted!")
        self.assertTrue(v01_tax.exists(), "Historical archetypes_v0.1.json was deleted!")


if __name__ == "__main__":
    unittest.main()
