#!/usr/bin/env python3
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
import os
import secrets
import sqlite3
import sys
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

CUSTODIAN_DIR = os.path.join(PROJECT_ROOT, "outputs", "treasury_custodian")
CUSTODIAN_DB_PATH = os.path.join(CUSTODIAN_DIR, "independent_treasury_ledger.db")

ALLOWED_ACCOUNTS = {
    "tenant-daxda-treasury": "DAXDA Founder Treasury (Stripe Treasury / Fifth Third Bank US ****4400)",
    "tenant-hardware-expansion-pool": "DAXDA Hardware Expansion Pool (DePIN CapEx Reserve)",
}

GENESIS_HASH = "0" * 64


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
        return {
            "custodian_ledger_path": self.db_path,
            "authority_model": "SEPARATED_OPERATOR_PROPOSAL_VS_CUSTODIAN_SETTLEMENT",
            "chain_integrity": self.verify_chain(),
            "accounts": accounts,
            "pending_proposals": pending,
            "recent_settled_entries": recent_entries,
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
