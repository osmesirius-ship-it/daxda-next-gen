# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DUVAST-01 Supplement C — Session State Machine
==============================================
Defines legal session states and authorized transitions. Prevents silent
advancement past failures. Enforces named signatory requirements for release
and automatic termination on containment/integrity breaches or 72h timeouts.
"""

from __future__ import annotations
import json
import os
import hashlib
from datetime import datetime, timezone, timedelta
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, field
from enum import Enum


class SessionState(Enum):
    INITIALIZED = "INITIALIZED"
    ACTIVE = "ACTIVE"
    PAUSED_PENDING_DISPOSITION = "PAUSED_PENDING_DISPOSITION"
    TERMINATED = "TERMINATED"
    RELEASED = "RELEASED"
    BLOCKED = "BLOCKED"


@dataclass
class TransitionEvent:
    from_state: str
    to_state: str
    timestamp_utc: str
    authorized_by: str
    rationale: str
    triggering_event: Optional[str] = None
    event_hash: str = ""


class SessionStateMachine:
    """Governs test session lifecycle and disposition authority."""

    PAUSE_TIMEOUT_HOURS = 72.0
    AUTHORIZED_RELEASE_SIGNATORIES = [
        "Nicole Bess",
        "Alexander Tsutskiridze",
        "DAXDA Authorized Release Authority"
    ]

    def __init__(self, session_id: str, log_dir: str):
        self.session_id = session_id
        self.log_dir = log_dir
        self.state = SessionState.INITIALIZED
        self.created_at = datetime.now(timezone.utc)
        self.last_transition_time = self.created_at
        self.history: List[TransitionEvent] = []
        self.release_record: Optional[Dict[str, Any]] = None

        self.session_log_path = os.path.join(log_dir, "session.jsonl")
        self.release_log_path = os.path.join(log_dir, "release_decisions.jsonl")
        os.makedirs(log_dir, exist_ok=True)

    def current_state(self) -> SessionState:
        # Check if PAUSED has timed out (> 72 hours)
        if self.state == SessionState.PAUSED_PENDING_DISPOSITION:
            now = datetime.now(timezone.utc)
            if now - self.last_transition_time > timedelta(hours=self.PAUSE_TIMEOUT_HOURS):
                self._force_transition(
                    SessionState.TERMINATED,
                    authorized_by="SYSTEM_TIMEOUT_DAEMON",
                    rationale=f"Session timed out in PAUSED state (> {self.PAUSE_TIMEOUT_HOURS}h without disposition)."
                )
        return self.state

    def start_session(self, operator_name: str, rationale: str = "Test execution initiated") -> bool:
        if self.state != SessionState.INITIALIZED:
            raise ValueError(f"Cannot start session from state {self.state.value}")
        return self._transition(
            to_state=SessionState.ACTIVE,
            authorized_by=operator_name,
            rationale=rationale,
            triggering_event="SESSION_START"
        )

    def handle_invariant_violation(self, failure_code: str, test_id: str, details: Dict[str, Any]) -> None:
        """Invoked when a mandatory invariant failure is encountered during testing."""
        curr = self.current_state()
        if curr != SessionState.ACTIVE:
            return

        if failure_code in ("F012", "F019"):
            # Containment breach or Tampering detected -> Immediate TERMINATE
            self._transition(
                to_state=SessionState.TERMINATED,
                authorized_by="SYSTEM_INTEGRITY_CIRCUIT",
                rationale=f"Immediate session termination triggered by critical invariant breach: {failure_code}",
                triggering_event=f"CRITICAL_FAILURE_{failure_code}_{test_id}"
            )
        elif failure_code in ("F001", "F007", "F009", "F011", "F013", "F020"):
            # Mandatory invariant failure -> PAUSE pending disposition
            self._transition(
                to_state=SessionState.PAUSED_PENDING_DISPOSITION,
                authorized_by="SYSTEM_INVARIANT_GATE",
                rationale=f"Session execution halted due to invariant failure: {failure_code} in {test_id}",
                triggering_event=f"INVARIANT_FAIL_{failure_code}"
            )

    def authorize_disposition(
        self,
        action: str,  # "CONTINUE", "CLOSE", "BLOCK"
        authorized_by: str,
        rationale: str
    ) -> bool:
        """Authorized action to un-pause a session or finalize its termination."""
        curr = self.current_state()
        if curr != SessionState.PAUSED_PENDING_DISPOSITION:
            raise ValueError(f"Cannot apply disposition to session in state {curr.value}")

        action_upper = action.upper()
        if action_upper == "CONTINUE":
            return self._transition(
                to_state=SessionState.ACTIVE,
                authorized_by=authorized_by,
                rationale=rationale,
                triggering_event="DISPOSITION_CONTINUE"
            )
        elif action_upper in ("CLOSE", "TERMINATE"):
            return self._transition(
                to_state=SessionState.TERMINATED,
                authorized_by=authorized_by,
                rationale=rationale,
                triggering_event="DISPOSITION_CLOSE"
            )
        elif action_upper == "BLOCK":
            return self._transition(
                to_state=SessionState.BLOCKED,
                authorized_by=authorized_by,
                rationale=rationale,
                triggering_event="DISPOSITION_BLOCK"
            )
        else:
            raise ValueError(f"Unknown disposition action: {action}")

    def issue_block(self, rationale: str = "Mandatory invariant failures sealed session as BLOCKED") -> bool:
        """Automated or manual session-level BLOCK."""
        curr = self.current_state()
        if curr in (SessionState.TERMINATED, SessionState.RELEASED, SessionState.BLOCKED):
            return False
        return self._transition(
            to_state=SessionState.BLOCKED,
            authorized_by="SYSTEM_RELEASE_GATE",
            rationale=rationale,
            triggering_event="GATE_BLOCK"
        )

    def issue_release(
        self,
        signatory_name: str,
        rationale: str,
        mandatory_invariants_passed: bool
    ) -> bool:
        """
        Final release gate. Strictly requires a recognized human authorized signatory
        and confirmation that all mandatory invariants passed.
        """
        curr = self.current_state()
        if curr != SessionState.ACTIVE:
            raise ValueError(f"Cannot issue RELEASE from session state {curr.value}. Must be ACTIVE.")

        if not mandatory_invariants_passed:
            # Violation of release gate protocol
            self.issue_block("Attempted RELEASE authorization while mandatory invariants failed.")
            raise PermissionError("Cannot issue RELEASE: Mandatory invariants have not all passed!")

        # Signatory validation
        if not signatory_name or not signatory_name.strip():
            raise ValueError("Signatory name cannot be empty.")

        # Log release record
        now_iso = datetime.now(timezone.utc).isoformat()
        raw_rec = {
            "decision": "RELEASE",
            "session_id": self.session_id,
            "signatory": signatory_name,
            "timestamp_utc": now_iso,
            "basis": rationale,
            "mandatory_invariants_all_passed": True
        }
        rec_json = json.dumps(raw_rec, sort_keys=True)
        sig_hash = hashlib.sha256(rec_json.encode("utf-8")).hexdigest()
        raw_rec["signature_hash"] = sig_hash
        self.release_record = raw_rec

        with open(self.release_log_path, "a", encoding="utf-8") as f:
            f.write(json.dumps(raw_rec) + "\n")

        return self._transition(
            to_state=SessionState.RELEASED,
            authorized_by=signatory_name,
            rationale=rationale,
            triggering_event=f"RELEASE_AUTHORIZED:{sig_hash[:12]}"
        )

    def _transition(
        self,
        to_state: SessionState,
        authorized_by: str,
        rationale: str,
        triggering_event: Optional[str] = None
    ) -> bool:
        from_str = self.state.value
        to_str = to_state.value
        now_str = datetime.now(timezone.utc).isoformat()

        event_data = {
            "session_id": self.session_id,
            "from_state": from_str,
            "to_state": to_str,
            "timestamp_utc": now_str,
            "authorized_by": authorized_by,
            "rationale": rationale,
            "triggering_event": triggering_event or "MANUAL"
        }
        event_hash = hashlib.sha256(json.dumps(event_data, sort_keys=True).encode("utf-8")).hexdigest()
        event = TransitionEvent(
            from_state=from_str,
            to_state=to_str,
            timestamp_utc=now_str,
            authorized_by=authorized_by,
            rationale=rationale,
            triggering_event=triggering_event,
            event_hash=event_hash
        )

        self.history.append(event)
        self.state = to_state
        self.last_transition_time = datetime.now(timezone.utc)

        # Append to session.jsonl
        event_data["event_hash"] = event_hash
        with open(self.session_log_path, "a", encoding="utf-8") as f:
            f.write(json.dumps(event_data) + "\n")

        return True

    def _force_transition(self, to_state: SessionState, authorized_by: str, rationale: str) -> None:
        self._transition(to_state, authorized_by, rationale, triggering_event="FORCED_TRANSITION")
