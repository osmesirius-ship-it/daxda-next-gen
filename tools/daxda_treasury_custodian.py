#!/usr/bin/env python3
# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA Next-Gen — Independent Treasury Custodian Ledger
======================================================
Enforces strict separation between AI operator authority and treasury custody:

  1. AI Operator Plane (Proposal-Only):
     - May submit Merkle-sealed settlement or capital-allocation proposals
       (e.g., DePIN broker epoch sweeps, Hardware Expansion Pool rollovers).
     - Holds ZERO write authority over settled custodian balances and ZERO
       payout/disbursement authority.

  2. Independent Custodian Plane (Human / Multi-Sig Approval):
     - Isolated SQLite ledger (`outputs/treasury_custodian/independent_treasury_ledger.db`)
       with an append-only SHA-256 hash-chained journal (`custodian_ledger_entries`).
     - Books credits ONLY upon explicit human custodian approval backed by a
       verified external settlement reference (Stripe / Federal Treasury EFT).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import secrets
import sqlite3
import sys
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Sequence

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

CUSTODIAN_DIR = os.path.join(PROJECT_ROOT, "outputs", "treasury_custodian")
CUSTODIAN_DB_PATH = os.path.join(CUSTODIAN_DIR, "independent_treasury_ledger.db")
TREASURY_SECRET_PATH = os.path.join(PROJECT_ROOT, ".env.treasury.secret")

ALLOWED_ACCOUNTS = {
    "tenant-daxda-treasury": "DAXDA Founder Treasury (Stripe Treasury / Fifth Third Bank US ****4400)",
    "tenant-hardware-expansion-pool": "DAXDA Hardware Expansion Pool (DePIN CapEx Reserve)",
    "tenant-ubi-citizen-dividend-pool": "DAXDA Citizen Dividend Pool (UBI Distribution Account)",
    "tenant-ubi-stabilization-reserve": "DAXDA UBI Stabilization Reserve (Shortfall Buffer)",
}

DEFAULT_UBI_POLICY = {
    "alpha_ops": 0.25,
    "alpha_hardware": 0.15,
    "alpha_stabilization": 0.10,
    "alpha_ubi": 0.50,
    "cadence": "MONTHLY",
    "base_floor_usd": 10.00,
    "cpi_ratio": 1.00,
    "currency_rail": "USD_STRIPE_TREASURY_EFT",
    "min_custodian_approvals": 2,
}

DISALLOWED_CUSTODIAN_TOKENS = ("dexter", "daxda ai", "ai operator", "autonomous agent")

GENESIS_HASH = "0" * 64


def _mask_digits(value: str, visible_tail: int = 4) -> str:
    """Return a redacted representation keeping only the last `visible_tail` characters."""
    cleaned = value.strip()
    if not cleaned:
        return ""
    if len(cleaned) <= visible_tail:
        return "*" * len(cleaned)
    return ("*" * (len(cleaned) - visible_tail)) + cleaned[-visible_tail:]


def _read_secret_env(secret_path: str = TREASURY_SECRET_PATH) -> Dict[str, str]:
    """Read key=value pairs from a gitignored local secret file (env vars take precedence)."""
    values: Dict[str, str] = {}
    if os.path.isfile(secret_path):
        with open(secret_path, "r", encoding="utf-8") as fh:
            for raw_line in fh:
                line = raw_line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                key, val = line.split("=", 1)
                key = key.strip()
                val = val.strip().strip('"').strip("'")
                if key:
                    values[key] = val
    return values


def load_treasury_settlement_profile(
    secret_path: str = TREASURY_SECRET_PATH,
    *,
    include_sensitive: bool = False,
) -> Dict[str, Any]:
    """Load the DAXDA Treasury settlement account profile from env or gitignored secret file.

    By default (`include_sensitive=False`), routing and account numbers are strictly masked
    and bound via a SHA3-512 fingerprint so raw banking credentials never leak to logs,
    SQLite ledgers, or CLI status output.
    """
    file_vals = _read_secret_env(secret_path)

    def _get(var_name: str) -> str:
        return os.environ.get(var_name) or file_vals.get(var_name, "")

    holder_name = _get("DAXDA_TREASURY_ACCOUNT_HOLDER_NAME")
    routing = _get("DAXDA_TREASURY_ROUTING_NUMBER")
    account = _get("DAXDA_TREASURY_ACCOUNT_NUMBER")
    bank_name = _get("DAXDA_TREASURY_BANK_NAME")
    account_type = _get("DAXDA_TREASURY_ACCOUNT_TYPE")
    custody_note = _get("DAXDA_TREASURY_CUSTODY_NOTE")
    holder_address = _get("DAXDA_TREASURY_HOLDER_ADDRESS")
    external_deposits_approved = _get("DAXDA_TREASURY_EXTERNAL_DEPOSITS_APPROVED").strip().lower() == "true"
    external_deposits_approved_by = _get("DAXDA_TREASURY_EXTERNAL_DEPOSITS_APPROVED_BY")
    external_deposits_approved_at = _get("DAXDA_TREASURY_EXTERNAL_DEPOSITS_APPROVED_AT")

    configured = bool(routing and account and bank_name)
    binding_sha3_512 = (
        hashlib.sha3_512(f"{bank_name}|{routing}|{account}|{holder_name}".encode("utf-8")).hexdigest()
        if configured
        else None
    )

    profile: Dict[str, Any] = {
        "configured": configured,
        "secret_source": "env_or_gitignored_secret_file",
        "external_deposits_approved": bool(configured and external_deposits_approved),
        "external_deposits_approved_by": external_deposits_approved_by if external_deposits_approved else None,
        "external_deposits_approved_at": external_deposits_approved_at if external_deposits_approved else None,
        "outbound_disbursements_enabled": False,
        "settlement_verification_required": True,
        "account_holder_name": holder_name,
        "bank_name": bank_name,
        "account_type": account_type,
        "custody_note": custody_note,
        "account_holder_address": holder_address,
        "routing_number_masked": _mask_digits(routing, 4),
        "account_number_masked": _mask_digits(account, 4),
        "account_binding_sha3_512": binding_sha3_512,
    }
    if include_sensitive:
        profile["routing_number"] = routing
        profile["account_number"] = account
    return profile


class IndependentTreasuryCustodian:
    """
    Append-only, hash-chained treasury ledger separated from AI operator authority.
    """

    def __init__(self, db_path: str = CUSTODIAN_DB_PATH):
        self.db_path = db_path
        os.makedirs(os.path.dirname(os.path.abspath(self.db_path)), exist_ok=True)
        self._init_schema()

    def _get_conn(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path, timeout=30.0)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA journal_mode = WAL;")
        conn.execute("PRAGMA synchronous = FULL;")
        return conn

    def _init_schema(self) -> None:
        now_iso = datetime.now(timezone.utc).isoformat()
        with self._get_conn() as conn:
            conn.execute("""
            CREATE TABLE IF NOT EXISTS custodian_accounts (
                account_id TEXT PRIMARY KEY,
                label TEXT NOT NULL,
                settled_balance_usd REAL NOT NULL DEFAULT 0.0,
                updated_at_utc TEXT NOT NULL
            );
            """)

            conn.execute("""
            CREATE TABLE IF NOT EXISTS allocation_proposals (
                proposal_id TEXT PRIMARY KEY,
                submitted_by_operator TEXT NOT NULL,
                proposal_type TEXT NOT NULL,
                target_account_id TEXT NOT NULL,
                proposed_amount_usd REAL NOT NULL,
                merkle_proof_root TEXT NOT NULL,
                metadata_json TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'PENDING_CUSTODIAN_APPROVAL',
                created_at_utc TEXT NOT NULL,
                reviewed_by_custodian TEXT,
                external_settlement_ref TEXT,
                decision_reason TEXT,
                reviewed_at_utc TEXT
            );
            """)

            conn.execute("""
            CREATE TABLE IF NOT EXISTS custodian_ledger_entries (
                seq INTEGER PRIMARY KEY AUTOINCREMENT,
                entry_id TEXT UNIQUE NOT NULL,
                proposal_id TEXT NOT NULL,
                account_id TEXT NOT NULL,
                amount_usd REAL NOT NULL,
                external_settlement_ref TEXT NOT NULL,
                approved_by_custodian TEXT NOT NULL,
                merkle_proof_root TEXT NOT NULL,
                prev_hash TEXT NOT NULL,
                entry_hash TEXT NOT NULL,
                timestamp_utc TEXT NOT NULL
            );
            """)

            for acct_id, label in ALLOWED_ACCOUNTS.items():
                conn.execute(
                    """
                    INSERT OR IGNORE INTO custodian_accounts (account_id, label, settled_balance_usd, updated_at_utc)
                    VALUES (?, ?, 0.0, ?);
                    """,
                    (acct_id, label, now_iso),
                )

            conn.execute("""
            CREATE TABLE IF NOT EXISTS ubi_policy_config (
                policy_id TEXT PRIMARY KEY,
                alpha_ops REAL NOT NULL,
                alpha_hardware REAL NOT NULL,
                alpha_stabilization REAL NOT NULL,
                alpha_ubi REAL NOT NULL,
                cadence TEXT NOT NULL,
                base_floor_usd REAL NOT NULL,
                cpi_ratio REAL NOT NULL,
                currency_rail TEXT NOT NULL,
                min_custodian_approvals INTEGER NOT NULL,
                updated_by_custodians_json TEXT NOT NULL,
                policy_hash TEXT NOT NULL,
                updated_at_utc TEXT NOT NULL
            );
            """)

            conn.execute("""
            CREATE TABLE IF NOT EXISTS ubi_recipients (
                recipient_id TEXT PRIMARY KEY,
                identity_proof_hash TEXT UNIQUE NOT NULL,
                payout_rail TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'ACTIVE',
                enrolled_by_custodian TEXT NOT NULL,
                enrolled_at_utc TEXT NOT NULL
            );
            """)

            conn.execute("""
            CREATE TABLE IF NOT EXISTS ubi_distribution_epochs (
                epoch_id TEXT PRIMARY KEY,
                submitted_by_operator TEXT NOT NULL,
                verified_revenue_usd REAL NOT NULL,
                recipient_count INTEGER NOT NULL,
                cpi_ratio REAL NOT NULL,
                inflation_adjusted_floor_usd REAL NOT NULL,
                ops_allocation_usd REAL NOT NULL,
                hardware_allocation_usd REAL NOT NULL,
                stabilization_inflow_usd REAL NOT NULL,
                stabilization_drawdown_usd REAL NOT NULL,
                rounding_dust_usd REAL NOT NULL,
                net_stabilization_delta_usd REAL NOT NULL,
                distributable_ubi_usd REAL NOT NULL,
                per_recipient_payout_usd REAL NOT NULL,
                shortfall_mode TEXT NOT NULL,
                payout_merkle_root TEXT NOT NULL,
                policy_hash TEXT NOT NULL,
                metadata_json TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'PENDING_CUSTODIAN_APPROVAL',
                approved_by_custodians_json TEXT,
                external_settlement_ref TEXT,
                decision_reason TEXT,
                created_at_utc TEXT NOT NULL,
                settled_at_utc TEXT
            );
            """)

            default_policy_hash = self._compute_policy_hash(DEFAULT_UBI_POLICY)
            conn.execute(
                """
                INSERT OR IGNORE INTO ubi_policy_config (
                    policy_id, alpha_ops, alpha_hardware, alpha_stabilization, alpha_ubi,
                    cadence, base_floor_usd, cpi_ratio, currency_rail, min_custodian_approvals,
                    updated_by_custodians_json, policy_hash, updated_at_utc
                ) VALUES ('active', ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
                """,
                (
                    DEFAULT_UBI_POLICY["alpha_ops"],
                    DEFAULT_UBI_POLICY["alpha_hardware"],
                    DEFAULT_UBI_POLICY["alpha_stabilization"],
                    DEFAULT_UBI_POLICY["alpha_ubi"],
                    DEFAULT_UBI_POLICY["cadence"],
                    DEFAULT_UBI_POLICY["base_floor_usd"],
                    DEFAULT_UBI_POLICY["cpi_ratio"],
                    DEFAULT_UBI_POLICY["currency_rail"],
                    DEFAULT_UBI_POLICY["min_custodian_approvals"],
                    json.dumps(["GENESIS_POLICY_DEFAULT"]),
                    default_policy_hash,
                    now_iso,
                ),
            )

    @staticmethod
    def _compute_policy_hash(policy: Dict[str, Any]) -> str:
        canonical = json.dumps(
            {
                "alpha_ops": round(float(policy["alpha_ops"]), 6),
                "alpha_hardware": round(float(policy["alpha_hardware"]), 6),
                "alpha_stabilization": round(float(policy["alpha_stabilization"]), 6),
                "alpha_ubi": round(float(policy["alpha_ubi"]), 6),
                "cadence": str(policy["cadence"]),
                "base_floor_usd": round(float(policy["base_floor_usd"]), 2),
                "cpi_ratio": round(float(policy["cpi_ratio"]), 6),
                "currency_rail": str(policy["currency_rail"]),
                "min_custodian_approvals": int(policy["min_custodian_approvals"]),
            },
            sort_keys=True,
            separators=(",", ":"),
        )
        return hashlib.sha256(canonical.encode("utf-8")).hexdigest()

    @staticmethod
    def _validate_human_custodians(custodian_names: Sequence[str], min_required: int) -> List[str]:
        cleaned: List[str] = []
        seen = set()
        for raw in custodian_names:
            name = (raw or "").strip()
            if not name:
                continue
            lowered = name.lower()
            if any(tok in lowered for tok in DISALLOWED_CUSTODIAN_TOKENS):
                raise ValueError(f"AI operator '{name}' cannot act as a human treasury custodian")
            if lowered not in seen:
                seen.add(lowered)
                cleaned.append(name)
        if len(cleaned) < int(min_required):
            raise ValueError(
                f"Multi-custodian quorum not met: {len(cleaned)} distinct human custodian(s) provided, "
                f"minimum required is {int(min_required)}"
            )
        return cleaned

    @staticmethod
    def _compute_payout_merkle_root(recipient_ids: List[str], per_recipient_usd: float) -> str:
        if not recipient_ids:
            return hashlib.sha256(b"EMPTY_UBI_RECIPIENT_SET").hexdigest()
        leaves = [
            hashlib.sha256(f"{rid}|{per_recipient_usd:.2f}".encode("utf-8")).hexdigest()
            for rid in sorted(recipient_ids)
        ]
        level = leaves
        while len(level) > 1:
            nxt: List[str] = []
            for i in range(0, len(level), 2):
                left = level[i]
                right = level[i + 1] if i + 1 < len(level) else left
                nxt.append(hashlib.sha256(f"{left}:{right}".encode("utf-8")).hexdigest())
            level = nxt
        return level[0]

    @staticmethod
    def _compute_entry_hash(
        prev_hash: str,
        entry_id: str,
        proposal_id: str,
        account_id: str,
        amount_usd: float,
        external_settlement_ref: str,
        approved_by_custodian: str,
        merkle_proof_root: str,
        timestamp_utc: str,
    ) -> str:
        payload = json.dumps(
            {
                "prev_hash": prev_hash,
                "entry_id": entry_id,
                "proposal_id": proposal_id,
                "account_id": account_id,
                "amount_usd": round(float(amount_usd), 6),
                "external_settlement_ref": external_settlement_ref,
                "approved_by_custodian": approved_by_custodian,
                "merkle_proof_root": merkle_proof_root,
                "timestamp_utc": timestamp_utc,
            },
            sort_keys=True,
            separators=(",", ":"),
        )
        return hashlib.sha256(payload.encode("utf-8")).hexdigest()

    # =========================================================================
    # OPERATOR PLANE (PROPOSAL-ONLY — ZERO CUSTODY / DISBURSEMENT AUTHORITY)
    # =========================================================================

    def submit_proposal(
        self,
        submitted_by_operator: str,
        proposal_type: str,
        target_account_id: str,
        proposed_amount_usd: float,
        merkle_proof_root: str,
        metadata: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """
        Records an AI operator allocation/settlement proposal for independent
        human custodian review. Never mutates settled balances.
        """
        if target_account_id not in ALLOWED_ACCOUNTS:
            raise ValueError(f"Unknown custodian account '{target_account_id}'. Allowed: {sorted(ALLOWED_ACCOUNTS)}")
        if float(proposed_amount_usd) < 0:
            raise ValueError("proposed_amount_usd must be non-negative")

        now_iso = datetime.now(timezone.utc).isoformat()
        proposal_id = f"prop_{secrets.token_hex(6)}"
        meta_json = json.dumps(metadata or {}, sort_keys=True)

        with self._get_conn() as conn:
            conn.execute(
                """
                INSERT INTO allocation_proposals (
                    proposal_id, submitted_by_operator, proposal_type, target_account_id,
                    proposed_amount_usd, merkle_proof_root, metadata_json, status, created_at_utc
                ) VALUES (?, ?, ?, ?, ?, ?, ?, 'PENDING_CUSTODIAN_APPROVAL', ?);
                """,
                (
                    proposal_id,
                    submitted_by_operator,
                    proposal_type,
                    target_account_id,
                    round(float(proposed_amount_usd), 2),
                    merkle_proof_root,
                    meta_json,
                    now_iso,
                ),
            )

        return {
            "status": "PENDING_CUSTODIAN_APPROVAL",
            "proposal_id": proposal_id,
            "submitted_by_operator": submitted_by_operator,
            "proposal_type": proposal_type,
            "target_account_id": target_account_id,
            "proposed_amount_usd": round(float(proposed_amount_usd), 2),
            "merkle_proof_root": merkle_proof_root,
            "created_at_utc": now_iso,
            "custodian_action_required": (
                f"python3 tools/daxda_treasury_custodian.py --approve {proposal_id} "
                f'--custodian "Nicole Bess" --external-ref <STRIPE_OR_EFT_REF> '
                f"--verified-usd {round(float(proposed_amount_usd), 2):.2f}"
            ),
        }

    # =========================================================================
    # CUSTODIAN PLANE (HUMAN APPROVAL & HASH-CHAINED SETTLEMENT)
    # =========================================================================

    def approve_proposal(
        self,
        proposal_id: str,
        custodian_name: str,
        external_settlement_ref: str,
        verified_external_usd: float,
        reason: str = "Verified external settlement approved by custodian",
    ) -> Dict[str, Any]:
        """
        Approves a pending operator proposal and appends an immutable, hash-chained
        credit entry to the independent treasury ledger.
        """
        if not custodian_name or not custodian_name.strip():
            raise ValueError("Explicit human custodian_name is required for approval")
        if not external_settlement_ref or not external_settlement_ref.strip():
            raise ValueError("external_settlement_ref (Stripe/EFT transaction ID) is required")

        now_iso = datetime.now(timezone.utc).isoformat()
        with self._get_conn() as conn:
            prop = conn.execute(
                "SELECT * FROM allocation_proposals WHERE proposal_id = ?;",
                (proposal_id,),
            ).fetchone()
            if not prop:
                raise KeyError(f"Proposal '{proposal_id}' not found")
            if prop["status"] != "PENDING_CUSTODIAN_APPROVAL":
                raise ValueError(f"Proposal '{proposal_id}' is not pending (current status: {prop['status']})")

            amount = round(float(prop["proposed_amount_usd"]), 2)
            if round(float(verified_external_usd), 2) < amount:
                raise ValueError(
                    f"Insufficient verified external funds: verified ${verified_external_usd:.2f} < proposed ${amount:.2f}"
                )

            last_entry = conn.execute(
                "SELECT entry_hash FROM custodian_ledger_entries ORDER BY seq DESC LIMIT 1;"
            ).fetchone()
            prev_hash = last_entry["entry_hash"] if last_entry else GENESIS_HASH

            entry_id = f"tle_{secrets.token_hex(6)}"
            entry_hash = self._compute_entry_hash(
                prev_hash=prev_hash,
                entry_id=entry_id,
                proposal_id=proposal_id,
                account_id=prop["target_account_id"],
                amount_usd=amount,
                external_settlement_ref=external_settlement_ref.strip(),
                approved_by_custodian=custodian_name.strip(),
                merkle_proof_root=prop["merkle_proof_root"],
                timestamp_utc=now_iso,
            )

            conn.execute(
                """
                INSERT INTO custodian_ledger_entries (
                    entry_id, proposal_id, account_id, amount_usd, external_settlement_ref,
                    approved_by_custodian, merkle_proof_root, prev_hash, entry_hash, timestamp_utc
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
                """,
                (
                    entry_id,
                    proposal_id,
                    prop["target_account_id"],
                    amount,
                    external_settlement_ref.strip(),
                    custodian_name.strip(),
                    prop["merkle_proof_root"],
                    prev_hash,
                    entry_hash,
                    now_iso,
                ),
            )

            conn.execute(
                """
                UPDATE custodian_accounts
                SET settled_balance_usd = ROUND(settled_balance_usd + ?, 2), updated_at_utc = ?
                WHERE account_id = ?;
                """,
                (amount, now_iso, prop["target_account_id"]),
            )

            conn.execute(
                """
                UPDATE allocation_proposals
                SET status = 'APPROVED_AND_SETTLED',
                    reviewed_by_custodian = ?,
                    external_settlement_ref = ?,
                    decision_reason = ?,
                    reviewed_at_utc = ?
                WHERE proposal_id = ?;
                """,
                (custodian_name.strip(), external_settlement_ref.strip(), reason, now_iso, proposal_id),
            )

        return {
            "status": "APPROVED_AND_SETTLED",
            "entry_id": entry_id,
            "proposal_id": proposal_id,
            "account_id": prop["target_account_id"],
            "amount_usd": amount,
            "external_settlement_ref": external_settlement_ref.strip(),
            "approved_by_custodian": custodian_name.strip(),
            "prev_hash": prev_hash,
            "entry_hash": entry_hash,
            "timestamp_utc": now_iso,
        }

    def reject_proposal(self, proposal_id: str, custodian_name: str, reason: str) -> Dict[str, Any]:
        if not custodian_name or not custodian_name.strip():
            raise ValueError("Explicit human custodian_name is required for rejection")
        now_iso = datetime.now(timezone.utc).isoformat()
        with self._get_conn() as conn:
            prop = conn.execute(
                "SELECT * FROM allocation_proposals WHERE proposal_id = ?;",
                (proposal_id,),
            ).fetchone()
            if not prop:
                raise KeyError(f"Proposal '{proposal_id}' not found")
            if prop["status"] != "PENDING_CUSTODIAN_APPROVAL":
                raise ValueError(f"Proposal '{proposal_id}' is not pending (current status: {prop['status']})")
            conn.execute(
                """
                UPDATE allocation_proposals
                SET status = 'REJECTED',
                    reviewed_by_custodian = ?,
                    decision_reason = ?,
                    reviewed_at_utc = ?
                WHERE proposal_id = ?;
                """,
                (custodian_name.strip(), reason, now_iso, proposal_id),
            )
        return {
            "status": "REJECTED",
            "proposal_id": proposal_id,
            "reviewed_by_custodian": custodian_name.strip(),
            "reason": reason,
            "reviewed_at_utc": now_iso,
        }

    def verify_chain(self) -> Dict[str, Any]:
        """Verifies integrity of the entire append-only SHA-256 hash chain."""
        with self._get_conn() as conn:
            rows = conn.execute("SELECT * FROM custodian_ledger_entries ORDER BY seq ASC;").fetchall()

        expected_prev = GENESIS_HASH
        for row in rows:
            if row["prev_hash"] != expected_prev:
                return {
                    "valid": False,
                    "entries_checked": row["seq"],
                    "error": f"Chain break at seq {row['seq']} ({row['entry_id']}): prev_hash mismatch",
                }
            recomputed = self._compute_entry_hash(
                prev_hash=row["prev_hash"],
                entry_id=row["entry_id"],
                proposal_id=row["proposal_id"],
                account_id=row["account_id"],
                amount_usd=row["amount_usd"],
                external_settlement_ref=row["external_settlement_ref"],
                approved_by_custodian=row["approved_by_custodian"],
                merkle_proof_root=row["merkle_proof_root"],
                timestamp_utc=row["timestamp_utc"],
            )
            if recomputed != row["entry_hash"]:
                return {
                    "valid": False,
                    "entries_checked": row["seq"],
                    "error": f"Tamper detected at seq {row['seq']} ({row['entry_id']}): entry_hash mismatch",
                }
            expected_prev = row["entry_hash"]

        return {
            "valid": True,
            "entries_checked": len(rows),
            "head_hash": expected_prev,
        }

    # =========================================================================
    # UBI CITIZEN DIVIDEND LAYER (CLOSED 5-EQUATION DISTRIBUTION & GOVERNANCE)
    # =========================================================================

    def get_ubi_policy(self) -> Dict[str, Any]:
        with self._get_conn() as conn:
            row = conn.execute("SELECT * FROM ubi_policy_config WHERE policy_id = 'active';").fetchone()
        if not row:
            raise RuntimeError("Active UBI policy configuration is missing")
        d = dict(row)
        d["updated_by_custodians"] = json.loads(d.pop("updated_by_custodians_json"))
        return d

    def update_ubi_policy(
        self,
        custodian_names: Sequence[str],
        *,
        alpha_ops: float,
        alpha_hardware: float,
        alpha_stabilization: float,
        alpha_ubi: float,
        base_floor_usd: float = 10.00,
        cpi_ratio: float = 1.00,
        cadence: str = "MONTHLY",
        currency_rail: str = "USD_STRIPE_TREASURY_EFT",
        min_custodian_approvals: Optional[int] = None,
    ) -> Dict[str, Any]:
        """Updates UBI distribution parameters. Requires multi-custodian human quorum; AI operators are blocked."""
        current = self.get_ubi_policy()
        custodians = self._validate_human_custodians(custodian_names, current["min_custodian_approvals"])

        weights = [float(alpha_ops), float(alpha_hardware), float(alpha_stabilization), float(alpha_ubi)]
        if any(w < 0.0 for w in weights):
            raise ValueError("All allocation weights must be non-negative")
        if abs(sum(weights) - 1.0) > 1e-6:
            raise ValueError(f"Allocation weights must sum to 1.0 (got {sum(weights):.6f})")
        if float(base_floor_usd) < 0.0:
            raise ValueError("base_floor_usd must be non-negative")
        if float(cpi_ratio) <= 0.0:
            raise ValueError("cpi_ratio must be strictly positive")

        new_min = int(min_custodian_approvals) if min_custodian_approvals is not None else int(current["min_custodian_approvals"])
        if new_min < 1:
            raise ValueError("min_custodian_approvals must be >= 1")

        new_policy = {
            "alpha_ops": round(float(alpha_ops), 6),
            "alpha_hardware": round(float(alpha_hardware), 6),
            "alpha_stabilization": round(float(alpha_stabilization), 6),
            "alpha_ubi": round(float(alpha_ubi), 6),
            "cadence": str(cadence).strip().upper(),
            "base_floor_usd": round(float(base_floor_usd), 2),
            "cpi_ratio": round(float(cpi_ratio), 6),
            "currency_rail": str(currency_rail).strip(),
            "min_custodian_approvals": new_min,
        }
        policy_hash = self._compute_policy_hash(new_policy)
        now_iso = datetime.now(timezone.utc).isoformat()

        with self._get_conn() as conn:
            conn.execute(
                """
                UPDATE ubi_policy_config
                SET alpha_ops = ?, alpha_hardware = ?, alpha_stabilization = ?, alpha_ubi = ?,
                    cadence = ?, base_floor_usd = ?, cpi_ratio = ?, currency_rail = ?,
                    min_custodian_approvals = ?, updated_by_custodians_json = ?,
                    policy_hash = ?, updated_at_utc = ?
                WHERE policy_id = 'active';
                """,
                (
                    new_policy["alpha_ops"],
                    new_policy["alpha_hardware"],
                    new_policy["alpha_stabilization"],
                    new_policy["alpha_ubi"],
                    new_policy["cadence"],
                    new_policy["base_floor_usd"],
                    new_policy["cpi_ratio"],
                    new_policy["currency_rail"],
                    new_policy["min_custodian_approvals"],
                    json.dumps(custodians),
                    policy_hash,
                    now_iso,
                ),
            )
        return self.get_ubi_policy()

    def register_ubi_recipient(
        self,
        recipient_id: str,
        identity_proof_hash: str,
        custodian_name: str,
        payout_rail: str = "USD_STRIPE_TREASURY_EFT",
    ) -> Dict[str, Any]:
        """Enrolls a verified unique recipient (1-person-1-share enforced by unique identity_proof_hash)."""
        custodians = self._validate_human_custodians([custodian_name], 1)
        rid = (recipient_id or "").strip()
        proof = (identity_proof_hash or "").strip()
        if not rid or not proof:
            raise ValueError("recipient_id and identity_proof_hash are required")

        now_iso = datetime.now(timezone.utc).isoformat()
        with self._get_conn() as conn:
            conn.execute(
                """
                INSERT INTO ubi_recipients (
                    recipient_id, identity_proof_hash, payout_rail, status,
                    enrolled_by_custodian, enrolled_at_utc
                ) VALUES (?, ?, ?, 'ACTIVE', ?, ?);
                """,
                (rid, proof, payout_rail.strip(), custodians[0], now_iso),
            )
        return {
            "recipient_id": rid,
            "identity_proof_hash": proof,
            "payout_rail": payout_rail.strip(),
            "status": "ACTIVE",
            "enrolled_by_custodian": custodians[0],
            "enrolled_at_utc": now_iso,
        }

    def propose_ubi_epoch_distribution(
        self,
        submitted_by_operator: str,
        verified_revenue_usd: float,
        *,
        cpi_ratio: Optional[float] = None,
        metadata: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """
        Operator Plane (PROPOSAL-ONLY): Computes the closed 5-equation UBI distribution
        for an epoch and records a Merkle-sealed proposal without mutating any balances.
        """
        if float(verified_revenue_usd) < 0.0:
            raise ValueError("verified_revenue_usd must be non-negative")

        policy = self.get_ubi_policy()
        eff_cpi = float(cpi_ratio) if cpi_ratio is not None else float(policy["cpi_ratio"])
        if eff_cpi <= 0.0:
            raise ValueError("cpi_ratio must be strictly positive")

        with self._get_conn() as conn:
            recipient_rows = conn.execute(
                "SELECT recipient_id FROM ubi_recipients WHERE status = 'ACTIVE' ORDER BY recipient_id ASC;"
            ).fetchall()
            reserve_row = conn.execute(
                "SELECT settled_balance_usd FROM custodian_accounts WHERE account_id = 'tenant-ubi-stabilization-reserve';"
            ).fetchone()

        recipient_ids = [r["recipient_id"] for r in recipient_rows]
        n_recipients = len(recipient_ids)
        reserve_cents = round(float(reserve_row["settled_balance_usd"]) * 100) if reserve_row else 0

        # Exact integer-cent 5-equation closure (conserves every cent)
        rev_cents = round(float(verified_revenue_usd) * 100)
        ops_cents = int(math.floor(rev_cents * float(policy["alpha_ops"])))
        hw_cents = int(math.floor(rev_cents * float(policy["alpha_hardware"])))
        stab_inflow_cents = int(math.floor(rev_cents * float(policy["alpha_stabilization"])))
        gross_ubi_cents = rev_cents - ops_cents - hw_cents - stab_inflow_cents

        floor_per_recipient_cents = round(float(policy["base_floor_usd"]) * eff_cpi * 100)
        target_floor_cents = n_recipients * floor_per_recipient_cents

        if n_recipients == 0:
            drawdown_cents = 0
            shortfall_mode = "NO_ACTIVE_RECIPIENTS"
        elif gross_ubi_cents >= target_floor_cents:
            drawdown_cents = 0
            shortfall_mode = "NORMAL_SURPLUS"
        else:
            deficit_cents = target_floor_cents - gross_ubi_cents
            drawdown_cents = min(reserve_cents, deficit_cents)
            shortfall_mode = "RESERVE_FLOOR_DEFENDED" if drawdown_cents == deficit_cents else "PRO_RATA_SOLVENCY_SCALED"

        available_ubi_cents = gross_ubi_cents + drawdown_cents
        if n_recipients > 0:
            per_recipient_cents = available_ubi_cents // n_recipients
            distributable_ubi_cents = per_recipient_cents * n_recipients
            dust_cents = available_ubi_cents - distributable_ubi_cents
        else:
            per_recipient_cents = 0
            distributable_ubi_cents = 0
            dust_cents = available_ubi_cents

        net_stab_delta_cents = stab_inflow_cents - drawdown_cents + dust_cents
        per_recipient_usd = round(per_recipient_cents / 100.0, 2)
        payout_merkle_root = self._compute_payout_merkle_root(recipient_ids, per_recipient_usd)

        epoch_id = f"ubi_ep_{secrets.token_hex(6)}"
        now_iso = datetime.now(timezone.utc).isoformat()
        meta_json = json.dumps(metadata or {}, sort_keys=True)

        with self._get_conn() as conn:
            conn.execute(
                """
                INSERT INTO ubi_distribution_epochs (
                    epoch_id, submitted_by_operator, verified_revenue_usd, recipient_count,
                    cpi_ratio, inflation_adjusted_floor_usd, ops_allocation_usd,
                    hardware_allocation_usd, stabilization_inflow_usd, stabilization_drawdown_usd,
                    rounding_dust_usd, net_stabilization_delta_usd, distributable_ubi_usd,
                    per_recipient_payout_usd, shortfall_mode, payout_merkle_root, policy_hash,
                    metadata_json, status, created_at_utc
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'PENDING_CUSTODIAN_APPROVAL', ?);
                """,
                (
                    epoch_id,
                    submitted_by_operator,
                    round(rev_cents / 100.0, 2),
                    n_recipients,
                    round(eff_cpi, 6),
                    round(floor_per_recipient_cents / 100.0, 2),
                    round(ops_cents / 100.0, 2),
                    round(hw_cents / 100.0, 2),
                    round(stab_inflow_cents / 100.0, 2),
                    round(drawdown_cents / 100.0, 2),
                    round(dust_cents / 100.0, 2),
                    round(net_stab_delta_cents / 100.0, 2),
                    round(distributable_ubi_cents / 100.0, 2),
                    per_recipient_usd,
                    shortfall_mode,
                    payout_merkle_root,
                    policy["policy_hash"],
                    meta_json,
                    now_iso,
                ),
            )

        return {
            "status": "PENDING_CUSTODIAN_APPROVAL",
            "epoch_id": epoch_id,
            "submitted_by_operator": submitted_by_operator,
            "verified_revenue_usd": round(rev_cents / 100.0, 2),
            "recipient_count": n_recipients,
            "cpi_ratio": round(eff_cpi, 6),
            "inflation_adjusted_floor_usd": round(floor_per_recipient_cents / 100.0, 2),
            "ops_allocation_usd": round(ops_cents / 100.0, 2),
            "hardware_allocation_usd": round(hw_cents / 100.0, 2),
            "stabilization_inflow_usd": round(stab_inflow_cents / 100.0, 2),
            "stabilization_drawdown_usd": round(drawdown_cents / 100.0, 2),
            "rounding_dust_usd": round(dust_cents / 100.0, 2),
            "net_stabilization_delta_usd": round(net_stab_delta_cents / 100.0, 2),
            "distributable_ubi_usd": round(distributable_ubi_cents / 100.0, 2),
            "per_recipient_payout_usd": per_recipient_usd,
            "shortfall_mode": shortfall_mode,
            "payout_merkle_root": payout_merkle_root,
            "policy_hash": policy["policy_hash"],
            "created_at_utc": now_iso,
        }

    def approve_ubi_epoch_distribution(
        self,
        epoch_id: str,
        custodian_names: Sequence[str],
        external_settlement_ref: str,
        verified_external_usd: float,
        reason: str = "Multi-custodian UBI epoch settlement approved",
    ) -> Dict[str, Any]:
        """
        Custodian Plane: Enforces multi-custodian human quorum, verifies external USD funds
        and reserve solvency, and appends hash-chained ledger entries atomically.
        """
        policy = self.get_ubi_policy()
        custodians = self._validate_human_custodians(custodian_names, policy["min_custodian_approvals"])
        if not external_settlement_ref or not external_settlement_ref.strip():
            raise ValueError("external_settlement_ref (Stripe/EFT transaction ID) is required")

        approver_label = ", ".join(custodians)
        now_iso = datetime.now(timezone.utc).isoformat()

        with self._get_conn() as conn:
            ep = conn.execute(
                "SELECT * FROM ubi_distribution_epochs WHERE epoch_id = ?;",
                (epoch_id,),
            ).fetchone()
            if not ep:
                raise KeyError(f"UBI epoch '{epoch_id}' not found")
            if ep["status"] != "PENDING_CUSTODIAN_APPROVAL":
                raise ValueError(f"UBI epoch '{epoch_id}' is not pending (current status: {ep['status']})")

            req_rev = round(float(ep["verified_revenue_usd"]), 2)
            if round(float(verified_external_usd), 2) < req_rev:
                raise ValueError(
                    f"Insufficient verified external funds: verified ${verified_external_usd:.2f} < epoch revenue ${req_rev:.2f}"
                )

            reserve_row = conn.execute(
                "SELECT settled_balance_usd FROM custodian_accounts WHERE account_id = 'tenant-ubi-stabilization-reserve';"
            ).fetchone()
            current_reserve = round(float(reserve_row["settled_balance_usd"]), 2) if reserve_row else 0.0
            if current_reserve + round(float(ep["net_stabilization_delta_usd"]), 2) < -1e-9:
                raise ValueError(
                    f"Stabilization reserve solvency violation: balance ${current_reserve:.2f} cannot cover net delta ${ep['net_stabilization_delta_usd']:.2f}"
                )

            allocations = [
                ("tenant-daxda-treasury", round(float(ep["ops_allocation_usd"]), 2)),
                ("tenant-hardware-expansion-pool", round(float(ep["hardware_allocation_usd"]), 2)),
                ("tenant-ubi-stabilization-reserve", round(float(ep["net_stabilization_delta_usd"]), 2)),
                ("tenant-ubi-citizen-dividend-pool", round(float(ep["distributable_ubi_usd"]), 2)),
            ]

            last_entry = conn.execute(
                "SELECT entry_hash FROM custodian_ledger_entries ORDER BY seq DESC LIMIT 1;"
            ).fetchone()
            prev_hash = last_entry["entry_hash"] if last_entry else GENESIS_HASH

            created_entries: List[Dict[str, Any]] = []
            for acct_id, delta_usd in allocations:
                if abs(delta_usd) < 1e-9:
                    continue
                entry_id = f"tle_{secrets.token_hex(6)}"
                entry_hash = self._compute_entry_hash(
                    prev_hash=prev_hash,
                    entry_id=entry_id,
                    proposal_id=epoch_id,
                    account_id=acct_id,
                    amount_usd=delta_usd,
                    external_settlement_ref=external_settlement_ref.strip(),
                    approved_by_custodian=approver_label,
                    merkle_proof_root=ep["payout_merkle_root"],
                    timestamp_utc=now_iso,
                )
                conn.execute(
                    """
                    INSERT INTO custodian_ledger_entries (
                        entry_id, proposal_id, account_id, amount_usd, external_settlement_ref,
                        approved_by_custodian, merkle_proof_root, prev_hash, entry_hash, timestamp_utc
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
                    """,
                    (
                        entry_id,
                        epoch_id,
                        acct_id,
                        delta_usd,
                        external_settlement_ref.strip(),
                        approver_label,
                        ep["payout_merkle_root"],
                        prev_hash,
                        entry_hash,
                        now_iso,
                    ),
                )
                conn.execute(
                    """
                    UPDATE custodian_accounts
                    SET settled_balance_usd = ROUND(settled_balance_usd + ?, 2), updated_at_utc = ?
                    WHERE account_id = ?;
                    """,
                    (delta_usd, now_iso, acct_id),
                )
                created_entries.append(
                    {
                        "entry_id": entry_id,
                        "account_id": acct_id,
                        "amount_usd": delta_usd,
                        "entry_hash": entry_hash,
                    }
                )
                prev_hash = entry_hash

            conn.execute(
                """
                UPDATE ubi_distribution_epochs
                SET status = 'APPROVED_AND_SETTLED',
                    approved_by_custodians_json = ?,
                    external_settlement_ref = ?,
                    decision_reason = ?,
                    settled_at_utc = ?
                WHERE epoch_id = ?;
                """,
                (json.dumps(custodians), external_settlement_ref.strip(), reason, now_iso, epoch_id),
            )

        return {
            "status": "APPROVED_AND_SETTLED",
            "epoch_id": epoch_id,
            "approved_by_custodians": custodians,
            "external_settlement_ref": external_settlement_ref.strip(),
            "per_recipient_payout_usd": round(float(ep["per_recipient_payout_usd"]), 2),
            "distributable_ubi_usd": round(float(ep["distributable_ubi_usd"]), 2),
            "payout_merkle_root": ep["payout_merkle_root"],
            "ledger_entries": created_entries,
            "head_hash": prev_hash,
            "settled_at_utc": now_iso,
        }

    def get_status(self) -> Dict[str, Any]:
        with self._get_conn() as conn:
            accounts = [dict(r) for r in conn.execute("SELECT * FROM custodian_accounts ORDER BY account_id;").fetchall()]
            pending = [
                dict(r)
                for r in conn.execute(
                    "SELECT * FROM allocation_proposals WHERE status = 'PENDING_CUSTODIAN_APPROVAL' ORDER BY created_at_utc DESC;"
                ).fetchall()
            ]
            recent_entries = [
                dict(r)
                for r in conn.execute("SELECT * FROM custodian_ledger_entries ORDER BY seq DESC LIMIT 10;").fetchall()
            ]
            active_recipients = conn.execute(
                "SELECT COUNT(*) AS cnt FROM ubi_recipients WHERE status = 'ACTIVE';"
            ).fetchone()["cnt"]
            recent_ubi_epochs = [
                dict(r)
                for r in conn.execute(
                    "SELECT * FROM ubi_distribution_epochs ORDER BY created_at_utc DESC LIMIT 5;"
                ).fetchall()
            ]
        return {
            "custodian_ledger_path": self.db_path,
            "authority_model": "SEPARATED_OPERATOR_PROPOSAL_VS_CUSTODIAN_SETTLEMENT",
            "settlement_profile": load_treasury_settlement_profile(include_sensitive=False),
            "chain_integrity": self.verify_chain(),
            "accounts": accounts,
            "pending_proposals": pending,
            "recent_settled_entries": recent_entries,
            "ubi_policy": self.get_ubi_policy(),
            "ubi_active_recipients": active_recipients,
            "recent_ubi_epochs": recent_ubi_epochs,
        }


def main() -> None:
    parser = argparse.ArgumentParser(description="DAXDA Independent Treasury Custodian CLI")
    parser.add_argument("--status", action="store_true", help="Show custodian balances, pending proposals, and chain status")
    parser.add_argument("--verify-chain", action="store_true", help="Verify SHA-256 hash-chain integrity")
    parser.add_argument("--approve", type=str, metavar="PROPOSAL_ID", help="Approve and settle a pending proposal")
    parser.add_argument("--reject", type=str, metavar="PROPOSAL_ID", help="Reject a pending proposal")
    parser.add_argument("--custodian", type=str, help="Human custodian name approving/rejecting")
    parser.add_argument("--external-ref", type=str, help="Verified external settlement ref (Stripe/EFT ID)")
    parser.add_argument("--verified-usd", type=float, help="Verified settled USD amount on external rail")
    parser.add_argument("--reason", type=str, default="Custodian decision", help="Audit reason")
    args = parser.parse_args()

    custodian = IndependentTreasuryCustodian()

    if args.verify_chain:
        print(json.dumps(custodian.verify_chain(), indent=2))
        return

    if args.approve:
        res = custodian.approve_proposal(
            proposal_id=args.approve,
            custodian_name=args.custodian or "",
            external_settlement_ref=args.external_ref or "",
            verified_external_usd=args.verified_usd if args.verified_usd is not None else 0.0,
            reason=args.reason,
        )
        print(json.dumps(res, indent=2))
        return

    if args.reject:
        res = custodian.reject_proposal(
            proposal_id=args.reject,
            custodian_name=args.custodian or "",
            reason=args.reason,
        )
        print(json.dumps(res, indent=2))
        return

    print(json.dumps(custodian.get_status(), indent=2))


if __name__ == "__main__":
    main()
