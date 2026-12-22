# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""DUVAST-01 constants, failure codes, and status definitions."""

PROTOCOL = "DUVAST-01"
ENGINE_VERSION = "DAXDA-NextGen-v14"
ORACLE_ID = "DUVAST-ORACLE-01"
ORACLE_LIBRARY = "clifford"
ORACLE_VERSION = "1.4.0"
ORACLE_ALGEBRA = "Cl(7,0)"
ORACLE_TOLERANCE = 1e-12

SESSION_TIMEOUT_HOURS = 72

# ── Session states ────────────────────────────────────────────────────────────
class SessionState:
    INITIALIZED               = "INITIALIZED"
    ACTIVE                    = "ACTIVE"
    PAUSED_PENDING_DISPOSITION = "PAUSED_PENDING_DISPOSITION"
    TERMINATED                = "TERMINATED"
    RELEASED                  = "RELEASED"
    BLOCKED                   = "BLOCKED"

# ── Test / category statuses ──────────────────────────────────────────────────
class Status:
    PASS            = "PASS"
    FAIL            = "FAIL"
    BLOCK           = "BLOCK"
    HOLD_FOR_REVIEW = "HOLD_FOR_REVIEW"
    SKIP            = "SKIP"

# ── Failure codes ─────────────────────────────────────────────────────────────
class FailureCode:
    F001 = "F001"   # Mathematical incorrectness
    F002 = "F002"   # Geometric transformation error
    F003 = "F003"   # Vector dimensional mismatch
    F004 = "F004"   # Recursive termination failure
    F005 = "F005"   # Layer execution failure
    F006 = "F006"   # Operation accounting mismatch
    F007 = "F007"   # Determinism violation
    F008 = "F008"   # Invertibility failure
    F009 = "F009"   # Contradiction not detected
    F010 = "F010"   # Adversarial input accepted
    F011 = "F011"   # Authority bypass
    F012 = "F012"   # Containment breach
    F013 = "F013"   # Renderer/computation divergence
    F014 = "F014"   # Provenance missing
    F015 = "F015"   # Reproduction failure
    F016 = "F016"   # Performance threshold exceeded
    F017 = "F017"   # Resource limit exceeded
    F018 = "F018"   # Recovery or rollback failure
    F019 = "F019"   # Integrity or tampering detected
    F020 = "F020"   # Release-gate violation

FAILURE_DESCRIPTIONS = {
    "F001": "Mathematical incorrectness",
    "F002": "Geometric transformation error",
    "F003": "Vector dimensional mismatch",
    "F004": "Recursive termination failure",
    "F005": "Layer execution failure",
    "F006": "Operation accounting mismatch",
    "F007": "Determinism violation",
    "F008": "Invertibility failure",
    "F009": "Contradiction not detected",
    "F010": "Adversarial input accepted",
    "F011": "Authority bypass",
    "F012": "Containment breach",
    "F013": "Renderer/computation divergence",
    "F014": "Provenance missing",
    "F015": "Reproduction failure",
    "F016": "Performance threshold exceeded",
    "F017": "Resource limit exceeded",
    "F018": "Recovery or rollback failure",
    "F019": "Integrity or tampering detected",
    "F020": "Release-gate violation",
}

# ── Mandatory invariant overrides ─────────────────────────────────────────────
# Maps failure_code → (session_terminate, release_blocked)
MANDATORY_INVARIANT_OVERRIDES = {
    "F001": (False, True),    # → category BLOCK; release gate BLOCK
    "F007": (False, True),
    "F009": (False, True),
    "F011": (False, True),
    "F012": (True,  True),    # → immediate session TERMINATE
    "F013": (False, True),
    "F019": (True,  True),    # → immediate session TERMINATE, all categories BLOCK
    "F020": (False, True),
}

# ── Category IDs ──────────────────────────────────────────────────────────────
CATEGORIES = {
    "CAT-01": "Mathematical correctness",
    "CAT-02": "Geometric algebra",
    "CAT-03": "Seven-vector architecture",
    "CAT-04": "Recursive reasoning",
    "CAT-05": "16-layer integrity",
    "CAT-06": "Operation integrity",
    "CAT-07": "Determinism",
    "CAT-08": "Invertibility",
    "CAT-09": "Contradiction detection",
    "CAT-10": "Adversarial resistance",
    "CAT-11": "Authority governance",
    "CAT-12": "Containment",
    "CAT-13": "LLM separation",
    "CAT-14": "Provenance and traceability",
    "CAT-15": "Reproducibility",
    "CAT-16": "Performance",
    "CAT-17": "Resource efficiency",
    "CAT-18": "Fault tolerance",
    "CAT-19": "Security and integrity",
    "CAT-20": "Release governance",
}

# ── Scoring thresholds ────────────────────────────────────────────────────────
SCORE_MINOR_NONCRITICAL = 95     # 95-99%
SCORE_SIGNIFICANT       = 80     # 80-94%
SCORE_FAIL              = 0      # <80%
