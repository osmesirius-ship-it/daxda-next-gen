#!/usr/bin/env python3
# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""Pure-Python stdlib unit tests for EARTH_TESSERACT_STANDALONE/earth_tesseract.py."""

from __future__ import annotations

import json
import math
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import earth_tesseract as et  # noqa: E402


class TestEarthTesseractStandalone(unittest.TestCase):
    def test_polytope_f_vector_and_euler(self) -> None:
        vs = et.vertices()
        es = et.edges(vs)
        fs = et.square_faces()
        cs = et.cubic_facets()
        self.assertEqual(len(vs), 16)
        self.assertEqual(len(es), 32)
        self.assertEqual(len(fs), 24)
        self.assertEqual(len(cs), 8)
        self.assertEqual(len(vs) - len(es) + len(fs) - len(cs), 0)

    def test_so4_six_planes_and_algebra(self) -> None:
        for plane in ("xy", "xz", "xw", "yz", "yw", "zw"):
            R = et.rotation_plane(plane, 0.53)
            self.assertLess(et.orthogonality_error(R), 1e-14)
            self.assertAlmostEqual(et.det4(R), 1.0, places=14)

        # Disjoint planes commute; sharing an axis generally does not commute
        R_xy = et.rotation_plane("xy", 0.61)
        R_zw = et.rotation_plane("zw", -0.47)
        R_xz = et.rotation_plane("xz", 0.52)
        self.assertLess(et.mat_max_diff(et.matmul4(R_xy, R_zw), et.matmul4(R_zw, R_xy)), 1e-15)
        self.assertGreater(et.mat_max_diff(et.matmul4(R_xy, R_xz), et.matmul4(R_xz, R_xy)), 1e-2)

        with self.assertRaises(ValueError):
            et.rotation_plane("vw", 0.1)

    def test_clifford_isoclinic_rotations(self) -> None:
        theta = 0.789
        for chirality in ("left", "right"):
            R_iso = et.isoclinic_double_rotation(theta, chirality)
            self.assertLess(et.orthogonality_error(R_iso), 1e-14)
            self.assertAlmostEqual(et.det4(R_iso), 1.0, places=14)
            for v in ((1.0, 0.0, 0.0, 0.0), (0.0, 0.0, 0.0, 3.5), (2.1, -1.3, 0.7, 4.2)):
                cos_angle = et.dot(v, et.matvec(R_iso, v)) / et.dot(v, v)
                self.assertAlmostEqual(cos_angle, math.cos(theta), places=14)

        Lq = et.left_isoclinic_quat((0.5, -0.5, 0.5, 0.5))
        Rp = et.right_isoclinic_quat((0.8, 0.0, -0.6, 0.0))
        self.assertLess(et.mat_max_diff(et.matmul4(Lq, Rp), et.matmul4(Rp, Lq)), 1e-15)

    def test_wgs84_geodesy_and_so4_containment(self) -> None:
        eq = et.wgs84_xyzw(0.0, 0.0, 0.0)
        north = et.wgs84_xyzw(90.0, 0.0, 0.0)
        self.assertAlmostEqual(eq[0], et.WGS84_A, places=7)
        self.assertAlmostEqual(north[2], et.WGS84_B, places=7)
        self.assertGreater(et.WGS84_A, et.WGS84_B)

        pt = et.wgs84_xyzw(37.7749, -122.4194, 0.0)
        ellipsoid_lhs = (pt[0] ** 2 + pt[1] ** 2) / (et.WGS84_A**2) + (pt[2] ** 2) / (et.WGS84_B**2)
        self.assertAlmostEqual(ellipsoid_lhs, 1.0, places=14)

    def test_orbital_shells_and_dyadic_envelopes(self) -> None:
        # LEO (2,000 km) fits inside H_0 (level 0)
        self.assertEqual(et.min_enclosing_envelope_level(et.WGS84_A + 2_000_000.0), 0)
        # Exact H_0 insphere boundary fits inside H_0 (level 0)
        self.assertEqual(et.min_enclosing_envelope_level(et.L0), 0)
        # GPS (20,200 km -> r ~ 26,578 km > L_1 = 25,484 km) requires H_2 (level 2, L_2 = 50,968 km)
        self.assertEqual(et.min_enclosing_envelope_level(et.WGS84_A + 20_200_000.0), 2)
        # GEO (35,786 km -> r ~ 42,164 km <= L_2 = 50,968 km) fits inside H_2 (level 2)
        self.assertEqual(et.min_enclosing_envelope_level(et.WGS84_A + 35_786_000.0), 2)

    def test_v1_backward_compatibility_and_cli_svg(self) -> None:
        v1_required_checks = {
            "vertices_16",
            "edges_32",
            "square_faces_24",
            "cubic_boundary_cells_8",
            "rotation_orthogonal",
            "rotation_determinant_plus_one",
            "rotation_preserves_norm",
            "earth_sample_containment",
            "subdivision_count_16_to_depth",
            "subdivision_volume_conservation",
            "boundary_euler_characteristic_zero",
        }
        with tempfile.TemporaryDirectory() as tmp:
            proc = subprocess.run(
                [sys.executable, str(HERE / "earth_tesseract.py"), "--depth", "3", "--out", tmp],
                capture_output=True,
                text=True,
                check=True,
            )
            stdout_data = json.loads(proc.stdout)
            self.assertTrue(stdout_data["all_checks_pass"])

            report_path = Path(tmp) / "validation_report.json"
            svg_path = Path(tmp) / "tesseract_projection.svg"
            self.assertTrue(report_path.is_file())
            self.assertTrue(svg_path.is_file())

            report = json.loads(report_path.read_text(encoding="utf-8"))
            self.assertTrue(v1_required_checks.issubset(set(report["checks"].keys())))
            self.assertTrue(report["all_checks_pass"])
            self.assertEqual(report["subdivision_cells"], 4096)

            # Parse SVG as strict XML to guarantee well-formedness
            root = ET.fromstring(svg_path.read_text(encoding="utf-8"))
            self.assertTrue(root.tag.endswith("svg"))


if __name__ == "__main__":
    unittest.main()
