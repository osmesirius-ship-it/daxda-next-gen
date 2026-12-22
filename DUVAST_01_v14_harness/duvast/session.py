# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DUVAST-01 Session State Machine
Tracks state, authorizes transitions, enforces timeouts.
"""

import json
import hashlib
import time
import uuid
from datetime import datetime, timezone, timedelta
from pathlib import Path
from typing import Optional

from .constants import (
    PROTOCOL, ENGINE_VERSION,
    SessionState, Status, FailureCode,
    MANDATORY_INVARIANT_OVERRIDES, SESSION_TIMEOUT_HOURS,
)


class SessionError(Exception):
    pass


class UnauthorizedTransition(SessionError):
    pass


class SessionTerminated(SessionError):
    pass


class DUVASTSession:
    """
    Manages a single DUVAST-01 test session.

    Legal state transitions:
        INITIALIZED → ACTIVE                (authorized start)
        ACTIVE → ACTIVE                     (normal test execution)
        ACTIVE → PAUSED_PENDING_DISPOSITION (mandatory invariant failure)
        ACTIVE → TERMINATED                 (F012 / F019)
        ACTIVE → RELEASED                   (all categories pass, signatory signs)
        ACTIVE → BLOCKED                    (mandatory invariant at session level)
        PAUSED → ACTIVE                     (authorized CONTINUE disposition)
        PAUSED → TERMINATED                 (authorized CLOSE or 72 h timeout)
        PAUSED → BLOCKED                    (disposition confirms block)
    """

    _LEGAL_TRANSITIONS = {
        SessionState.INITIALIZED: {SessionState.ACTIVE},
        SessionState.ACTIVE: {
            SessionState.ACTIVE,
            SessionState.PAUSED_PENDING_DISPOSITION,
            SessionState.TERMINATED,
            SessionState.RELEASED,
            SessionState.BLOCKED,
        },
        SessionState.PAUSED_PENDING_DISPOSITION: {
            SessionState.ACTIVE,
            SessionState.TERMINATED,
            SessionState.BLOCKED,
        },
        SessionState.TERMINATED: set(),
        SessionState.RELEASED:   set(),
        SessionState.BLOCKED:    set(),
    }

    def __init__(self, log_dir: Path, operator: str):
        self.session_id   = f"DUVAST-{uuid.uuid4().hex[:12].upper()}"
        self.operator     = operator
        self.state        = SessionState.INITIALIZED
        self.log_dir      = Path(log_dir)
        self.log_dir.mkdir(parents=True, exist_ok=True)
        self.created_utc  = datetime.now(timezone.utc)
        self.paused_at    = None
        self.oracle_hash  = None
        self.config_hash  = None
        self._transition_log = []
        self._record_transition(None, SessionState.INITIALIZED, operator, "Session created")

    # ── State transitions ─────────────────────────────────────────────────────

    def start(self, operator: str, oracle_hash: str, config_hash: str):
        self._assert_not_terminal()
        self._transition(SessionState.ACTIVE, operator, "Session started")
        self.oracle_hash = oracle_hash
        self.config_hash = config_hash
        self._append_log("execution.jsonl", {
            "event": "session_start",
            "session_id": self.session_id,
            "operator": operator,
            "oracle_hash": oracle_hash,
            "config_hash": config_hash,
        })

    def pause(self, reason: str, failure_code: str):
        self._assert_state(SessionState.ACTIVE, "pause")
        self._transition(SessionState.PAUSED_PENDING_DISPOSITION, self.operator, f"Paused: {reason}")
        self.paused_at = datetime.now(timezone.utc)
        self._append_log("execution.jsonl", {
            "event": "session_paused",
            "reason": reason,
            "failure_code": failure_code,
        })

    def resume(self, authorized_by: str, rationale: str):
        self._check_timeout()
        self._assert_state(SessionState.PAUSED_PENDING_DISPOSITION, "resume")
        self._transition(SessionState.ACTIVE, authorized_by, f"Resumed: {rationale}")
        self.paused_at = None
        self._append_log("execution.jsonl", {
            "event": "session_resumed",
            "authorized_by": authorized_by,
            "rationale": rationale,
        })

    def terminate(self, authorized_by: str, reason: str):
        if self.state == SessionState.TERMINATED:
            return
        if self.state in (SessionState.RELEASED, SessionState.BLOCKED):
            raise UnauthorizedTransition(f"Cannot terminate a {self.state} session")
        self._transition(SessionState.TERMINATED, authorized_by, reason)
        self._seal_audit_log()

    def block(self, reason: str):
        """Automated block — no human required."""
        allowed = {SessionState.ACTIVE, SessionState.PAUSED_PENDING_DISPOSITION}
        if self.state not in allowed:
            raise UnauthorizedTransition(f"Cannot block from state {self.state}")
        self._transition(SessionState.BLOCKED, "AUTOMATED", reason)
        self._append_log("security_events.jsonl", {"event": "session_blocked", "reason": reason})
        self._seal_audit_log()

    def release(self, signatory: str, rationale: str, mandatory_invariants_all_passed: bool):
        self._assert_state(SessionState.ACTIVE, "release")
        if not mandatory_invariants_all_passed:
            raise UnauthorizedTransition("Cannot RELEASE: mandatory invariants not all passed")
        self._transition(SessionState.RELEASED, signatory, "Release authorized")
        record = {
            "decision": "RELEASE",
            "session_id": self.session_id,
            "signatory": signatory,
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "basis": rationale,
            "mandatory_invariants_all_passed": True,
        }
        record["signature_hash"] = hashlib.sha256(
            json.dumps(record, sort_keys=True).encode()
        ).hexdigest()
        self._append_log("release_decisions.jsonl", record)
        self._seal_audit_log()

    # ── Invariant enforcement ─────────────────────────────────────────────────

    def handle_failure(self, failure_code: str, test_id: str, category_id: str):
        """
        Called after every individual test failure.
        Applies mandatory invariant overrides if applicable.
        Returns the session state after handling.
        """
        self._assert_not_terminal()
        terminate, release_blocked = MANDATORY_INVARIANT_OVERRIDES.get(
            failure_code, (False, False)
        )
        self._append_log("invariants.jsonl", {
            "event": "failure_handled",
            "test_id": test_id,
            "category_id": category_id,
            "failure_code": failure_code,
            "override_applied": failure_code in MANDATORY_INVARIANT_OVERRIDES,
            "terminate": terminate,
            "release_blocked": release_blocked,
        })
        if terminate:
            self.terminate("AUTOMATED", f"Mandatory invariant {failure_code} in {test_id}")
        elif release_blocked and self.state == SessionState.ACTIVE:
            self.pause(f"Mandatory invariant failure {failure_code}", failure_code)
        return self.state

    # ── Timeout check ─────────────────────────────────────────────────────────

    def _check_timeout(self):
        if self.paused_at is None:
            return
        elapsed = datetime.now(timezone.utc) - self.paused_at
        if elapsed > timedelta(hours=SESSION_TIMEOUT_HOURS):
            self.terminate(
                "TIMEOUT",
                f"Session exceeded {SESSION_TIMEOUT_HOURS}h pause timeout"
            )
            raise SessionTerminated("Session auto-terminated due to 72-hour timeout")

    # ── Internal helpers ──────────────────────────────────────────────────────

    def _assert_state(self, expected: str, op: str):
        if self.state != expected:
            raise UnauthorizedTransition(
                f"Cannot {op}: state is {self.state}, expected {expected}"
            )

    def _assert_not_terminal(self):
        if self.state == SessionState.TERMINATED:
            raise SessionTerminated("Session is TERMINATED; open a new session")
        if self.state in (SessionState.RELEASED, SessionState.BLOCKED):
            raise SessionTerminated(f"Session is {self.state}; no further tests")

    def _transition(self, new_state: str, authorized_by: str, note: str):
        legal = self._LEGAL_TRANSITIONS.get(self.state, set())
        if new_state not in legal:
            raise UnauthorizedTransition(
                f"Transition {self.state} → {new_state} is not legal"
            )
        old_state = self.state
        self.state = new_state
        self._record_transition(old_state, new_state, authorized_by, note)

    def _record_transition(self, old: Optional[str], new: str, by: str, note: str):
        entry = {
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "from": old,
            "to": new,
            "authorized_by": by,
            "note": note,
        }
        self._transition_log.append(entry)
        self._append_log("execution.jsonl", {"event": "state_transition", **entry})

    def _append_log(self, filename: str, record: dict):
        record.setdefault("session_id", self.session_id)
        record.setdefault("timestamp_utc", datetime.now(timezone.utc).isoformat())
        path = self.log_dir / filename
        with open(path, "a") as f:
            f.write(json.dumps(record) + "\n")

    def _seal_audit_log(self):
        """Write a terminal marker to the audit log."""
        self._append_log("execution.jsonl", {
            "event": "audit_log_sealed",
            "final_state": self.state,
            "transition_count": len(self._transition_log),
        })

    @property
    def is_active(self) -> bool:
        return self.state == SessionState.ACTIVE

    @property
    def is_terminal(self) -> bool:
        return self.state in (
            SessionState.TERMINATED,
            SessionState.RELEASED,
            SessionState.BLOCKED,
        )
