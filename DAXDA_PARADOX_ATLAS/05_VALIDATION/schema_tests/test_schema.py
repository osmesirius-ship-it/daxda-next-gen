# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA Paradox Atlas (DPA) — Schema & Epistemic Gate Validation Test Suite (Sprint 2)
====================================================================================
Author: Nicole Bess
Project: DPA-001
Status: Sprint 2 Workstream B & D Validation Suite
"""

import unittest
import pathlib
import sys

BASE_DIR = pathlib.Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(BASE_DIR))

from dpa_engine.storage import DPAStorageEngine
from dpa_engine.fingerprint import generate_fingerprint
from dpa_engine.models import (
    VALID_OBJECT_TYPES,
    VALID_DISCIPLINES,
    VALID_EVIDENTIARY_STATUSES,
    VALID_ARCHETYPES_V02,
)


class TestDPASchema(unittest.TestCase):
    def setUp(self):
        self.storage = DPAStorageEngine(BASE_DIR)
        self.paradoxes = self.storage.load_paradoxes()
        self.sources = self.storage.load_sources()
        self.rejected = self.storage.load_rejected()
        self.disputed = self.storage.load_disputed()

    def test_paradoxes_count_sprint2(self):
        self.assertEqual(len(self.paradoxes), 65, "Sprint 2 target requires exactly 65 verified corpus records.")

    def test_paradox_records_schema(self):
        for p in self.paradoxes:
            errors = p.validate()
            self.assertEqual(errors, [], f"Schema validation errors for {p.paradox_id}: {errors}")
            self.assertIn(p.record_type, VALID_OBJECT_TYPES)
            self.assertIn(p.discipline, VALID_DISCIPLINES)
            self.assertIn(p.verification.evidentiary_status, VALID_EVIDENTIARY_STATUSES)
            self.assertTrue(len(p.assumptions) >= 1)
            self.assertTrue(len(p.rules) >= 1)
            self.assertTrue(len(p.formal_representation) > 0)
            self.assertIn(p.archetypes.get("primary"), VALID_ARCHETYPES_V02)

    def test_constraint4_theorems_not_misclassified_as_contradictions(self):
        """Constraint 4: Counterintuitive formal theorems (ARCH-17, Skolem, Banach-Tarski, Vitali) must not be typed as inconsistent antinomies."""
        theorem_ids = {
            "DPA-MAT-000010", "DPA-MAT-000030", "DPA-MAT-000031", "DPA-MAT-000032",
            "DPA-CMP-000103", "DPA-CMP-000104", "DPA-CMP-000105",
        }
        for p in self.paradoxes:
            if p.paradox_id in theorem_ids:
                fp = generate_fingerprint(p)
                self.assertEqual(
                    fp.consistency_regime,
                    "LIMITATIVE_THEOREM_CONSISTENT",
                    f"{p.paradox_id} must be classified as LIMITATIVE_THEOREM_CONSISTENT.",
                )

    def test_anti_force_fit_unclassified_records_preserved(self):
        """Workstream B: Singleton mechanisms failing ARCH-01..ARCH-20 must be preserved as ARCH-UNCLASSIFIED."""
        unclassified = [p.paradox_id for p in self.paradoxes if p.archetypes.get("primary") == "ARCH-UNCLASSIFIED"]
        self.assertGreaterEqual(len(unclassified), 3, "Expected ARCH-UNCLASSIFIED singleton entries to be preserved.")

    def test_source_records_schema(self):
        self.assertGreaterEqual(len(self.sources), 65, "Expected at least 65 primary source records.")
        for s in self.sources:
            errors = s.validate()
            self.assertEqual(errors, [], f"Schema validation errors for {s.source_id}: {errors}")
            self.assertIn(s.tier, [1, 2, 3, 4, 5])
            self.assertTrue(s.claim_supported)
            self.assertIn(s.verification_status, VALID_EVIDENTIARY_STATUSES)

    def test_disputed_and_rejected_candidates_preserved(self):
        """Constraint 6: All rejected and disputed candidates must be preserved with explicit reasons."""
        self.assertGreaterEqual(len(self.rejected), 5, "Expected at least 5 rejected negative control records.")
        for r in self.rejected:
            self.assertTrue(r.candidate_id.startswith("REJ-"))
            self.assertTrue(r.falsification_receipt)
            self.assertTrue(r.formal_refutation)

        self.assertGreaterEqual(len(self.disputed), 2, "Expected at least 2 quarantined disputed candidate records.")
        for d in self.disputed:
            errs = d.validate()
            self.assertEqual(errs, [], f"Disputed record validation errors for {d.candidate_id}: {errs}")


if __name__ == "__main__":
    unittest.main()
