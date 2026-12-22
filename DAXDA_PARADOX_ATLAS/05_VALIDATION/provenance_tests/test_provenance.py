# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA Paradox Atlas (DPA) — Provenance & Evidence Verification Test Suite
=========================================================================
Author: Nicole Bess
Project: DPA-001
Status: Sprint 1 Validation Suite
"""

import unittest
import pathlib
import sys

BASE_DIR = pathlib.Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(BASE_DIR))

from dpa_engine.storage import DPAStorageEngine
from dpa_engine.verifier import DPAVerifier


class TestDPAProvenance(unittest.TestCase):
    def setUp(self):
        self.storage = DPAStorageEngine(BASE_DIR)
        self.paradoxes = self.storage.load_paradoxes()
        self.sources = self.storage.load_sources()
        self.verifier = DPAVerifier(self.paradoxes, self.sources)

    def test_provenance_audit(self):
        audit = self.verifier.verify_provenance_and_evidence()
        self.assertEqual(audit["provenance_errors"], [], f"Provenance link errors: {audit['provenance_errors']}")
        self.assertEqual(audit["insufficient_evidence_flags"], [], f"Insufficient evidence flags: {audit['insufficient_evidence_flags']}")
        self.assertEqual(audit["verified_count"], len(self.paradoxes), "All benchmark records should satisfy verified status criteria.")

    def test_every_paradox_has_tier_1_or_2_or_3_source(self):
        source_map = {}
        for s in self.sources:
            source_map.setdefault(s.paradox_id, []).append(s)

        for p in self.paradoxes:
            linked = source_map.get(p.paradox_id, [])
            self.assertTrue(len(linked) >= 1, f"{p.paradox_id} has no linked primary sources.")
            tiers = [s.tier for s in linked]
            self.assertTrue(any(t in [1, 2, 3] for t in tiers), f"{p.paradox_id} lacks Tier 1, 2, or 3 primary historical source.")

    def test_fragmentary_transmission_uncertainty_labels(self):
        for p in self.paradoxes:
            if p.verification.is_fragmentary_transmission:
                self.assertLessEqual(
                    p.verification.attribution_confidence_score,
                    0.95,
                    f"{p.paradox_id} has fragmentary transmission but attribution confidence score is not properly adjusted."
                )


if __name__ == "__main__":
    unittest.main()
