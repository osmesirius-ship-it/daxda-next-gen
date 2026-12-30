#!/usr/bin/env python3
# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
DAXDA Updated Multi-Methodology Valuation Engine (November 30, 2026).

Ingests live workspace evidence (authored codebase metrics, DUVAST-01 test
reports, SQLite billing_ledger.db, federal_registration_manifest.json,
fleet_telemetry.json, patent & USCO filings) and computes five independent
valuation models plus a reconciled blended fair market valuation range.
"""

from __future__ import annotations

import datetime as dt
import glob
import json
import os
import sqlite3
import subprocess
import sys
from pathlib import Path
from typing import Any, Dict, List, Tuple


CODE_EXTS = {".py", ".cpp", ".c", ".h", ".hpp", ".ts", ".tsx", ".js", ".rs", ".swift"}
DOC_EXTS = {".md", ".txt", ".json", ".html", ".yaml", ".yml"}
IGNORE_DIRS = {
    ".git",
    "__pycache__",
    ".pytest_cache",
    "node_modules",
    "voice_clone_venv",
    "venv",
    ".venv",
    "archive",
    "google-cloud-sdk",
    "dist",
    "build",
    "sandbox_jail",
}


def resolve_roots() -> Tuple[Path, Path]:
    """Resolve (workspace_root, daxda_next_gen_root)."""
    here = Path(__file__).resolve()
    daxda_root = here.parent.parent  # DAXDA-NEXTGEN/daxda-next-gen
    workspace_root = daxda_root.parent.parent  # /Users/user/daxda next gen
    return workspace_root, daxda_root


def count_lines_in_dir(base_dir: Path, exclude_subpaths: Tuple[str, ...] = ()) -> Dict[str, Any]:
    """Count authored code and documentation files/LOC, excluding vendor/archive dirs."""
    if not base_dir.exists():
        return {"exists": False, "code_files": 0, "code_loc": 0, "doc_files": 0, "doc_loc": 0}

    code_files = 0
    code_loc = 0
    doc_files = 0
    doc_loc = 0

    for dirpath, dirnames, filenames in os.walk(base_dir):
        dirnames[:] = [
            d for d in dirnames
            if d not in IGNORE_DIRS and not d.startswith(".")
        ]
        rel = os.path.relpath(dirpath, base_dir)
        if any(rel == ex or rel.startswith(ex + os.sep) for ex in exclude_subpaths):
            continue
        for fn in filenames:
            ext = Path(fn).suffix.lower()
            fp = Path(dirpath) / fn
            if ext in CODE_EXTS:
                code_files += 1
                try:
                    with fp.open("r", encoding="utf-8", errors="ignore") as f:
                        code_loc += sum(1 for _ in f)
                except OSError:
                    pass
            elif ext in DOC_EXTS:
                doc_files += 1
                try:
                    with fp.open("r", encoding="utf-8", errors="ignore") as f:
                        doc_loc += sum(1 for _ in f)
                except OSError:
                    pass

    return {
        "exists": True,
        "code_files": code_files,
        "code_loc": code_loc,
        "doc_files": doc_files,
        "doc_loc": doc_loc,
    }


def collect_pytest_count(daxda_root: Path) -> Dict[str, Any]:
    """Run pytest --collect-only -q to verify automated test suite footprint."""
    try:
        proc = subprocess.run(
            [sys.executable, "-m", "pytest", "--collect-only", "-q"],
            cwd=str(daxda_root),
            capture_output=True,
            text=True,
            timeout=30,
        )
        lines = [ln.strip() for ln in proc.stdout.splitlines() if ln.strip()]
        summary_line = lines[-1] if lines else ""
        collected = 0
        errors = 0
        for token in summary_line.split():
            if token.isdigit():
                # Parse patterns like "715 tests collected, 2 errors in 1.55s"
                pass
        import re
        m_col = re.search(r"(\d+)\s+tests?\s+collected", summary_line)
        m_err = re.search(r"(\d+)\s+errors?", summary_line)
        if m_col:
            collected = int(m_col.group(1))
        if m_err:
            errors = int(m_err.group(1))
        return {
            "collected_tests": collected,
            "collection_errors": errors,
            "summary_line": summary_line,
            "returncode": proc.returncode,
        }
    except Exception as exc:
        return {"collected_tests": None, "collection_errors": None, "error": str(exc)}


def audit_billing_ledger(db_path: Path) -> Dict[str, Any]:
    """Audit SQLite billing_ledger.db for verified revenue vs issued/simulated invoices."""
    if not db_path.exists():
        return {"exists": False}

    conn = sqlite3.connect(str(db_path))
    cur = conn.cursor()

    tenants = cur.execute("SELECT COUNT(*) FROM tenants").fetchone()[0]
    api_keys = cur.execute("SELECT COUNT(*) FROM api_keys WHERE status='ACTIVE'").fetchone()[0]
    usage_count, usage_sum = cur.execute(
        "SELECT COUNT(*), COALESCE(SUM(charge_usd), 0.0) FROM usage_records"
    ).fetchone()

    inv_by_status = [
        {"status": r[0], "count": r[1], "total_usd": round(float(r[2] or 0.0), 2)}
        for r in cur.execute(
            "SELECT status, COUNT(*), COALESCE(SUM(total_usd), 0.0) "
            "FROM enterprise_invoices GROUP BY status"
        ).fetchall()
    ]

    inv_by_counterparty = [
        {
            "company_name": r[0],
            "customer_email": r[1],
            "status": r[2],
            "count": r[3],
            "total_usd": round(float(r[4] or 0.0), 2),
        }
        for r in cur.execute(
            "SELECT company_name, customer_email, status, COUNT(*), COALESCE(SUM(total_usd), 0.0) "
            "FROM enterprise_invoices GROUP BY company_name, customer_email, status ORDER BY total_usd DESC"
        ).fetchall()
    ]

    sim_count, sim_usd = cur.execute(
        "SELECT COUNT(*), COALESCE(SUM(total_usd), 0.0) FROM enterprise_invoices "
        "WHERE stripe_invoice_id IS NULL OR stripe_invoice_id LIKE 'in_sim_%'"
    ).fetchone()
    live_stripe_inv_count, live_stripe_inv_usd = cur.execute(
        "SELECT COUNT(*), COALESCE(SUM(total_usd), 0.0) FROM enterprise_invoices "
        "WHERE stripe_invoice_id IS NOT NULL AND stripe_invoice_id NOT LIKE 'in_sim_%'"
    ).fetchone()
    paid_inv_count, paid_inv_usd = cur.execute(
        "SELECT COUNT(*), COALESCE(SUM(total_usd), 0.0) FROM enterprise_invoices WHERE status='PAID'"
    ).fetchone()

    deposits = [
        {
            "provider": r[0],
            "status": r[1],
            "count": r[2],
            "total_usd": round(float(r[3] or 0.0), 2),
        }
        for r in cur.execute(
            "SELECT payment_provider, status, COUNT(*), COALESCE(SUM(amount_usd), 0.0) "
            "FROM deposits GROUP BY payment_provider, status"
        ).fetchall()
    ]

    sweeps_count, sweeps_usd, sweeps_ops = cur.execute(
        "SELECT COUNT(*), COALESCE(SUM(gross_reward_usd), 0.0), COALESCE(SUM(physical_ops_swept), 0) "
        "FROM depin_epoch_sweeps"
    ).fetchone()

    payout_dests = [
        {
            "owner_name": r[0],
            "destination_type": r[1],
            "status": r[2],
        }
        for r in cur.execute(
            "SELECT owner_name, destination_type, status FROM payout_destinations"
        ).fetchall()
    ]

    conn.close()

    return {
        "exists": True,
        "tenants_count": tenants,
        "active_api_keys": api_keys,
        "metered_usage_calls": int(usage_count),
        "metered_usage_usd": round(float(usage_sum), 4),
        "invoices_by_status": inv_by_status,
        "invoices_by_counterparty": inv_by_counterparty,
        "invoices_simulated_or_null_stripe_id": {
            "count": int(sim_count),
            "total_usd": round(float(sim_usd), 2),
        },
        "invoices_live_stripe_issued_unpaid": {
            "count": int(live_stripe_inv_count),
            "total_usd": round(float(live_stripe_inv_usd), 2),
        },
        "invoices_paid": {
            "count": int(paid_inv_count),
            "total_usd": round(float(paid_inv_usd), 2),
        },
        "deposits": deposits,
        "depin_sweeps": {
            "count": int(sweeps_count),
            "gross_reward_usd": round(float(sweeps_usd), 2),
            "physical_ops_swept": int(sweeps_ops),
        },
        "payout_destinations": payout_dests,
        "gaap_verified_external_arr_usd": 0.0,
        "revenue_classification": "PRE_REVENUE_PRE_AWARD",
    }


def audit_workspace_evidence(workspace_root: Path, daxda_root: Path) -> Dict[str, Any]:
    """Gather verified metrics across the entire DAXDA workspace."""
    subdirs = {
        "daxda_engine": count_lines_in_dir(daxda_root / "daxda_engine"),
        "daxda_guard": count_lines_in_dir(daxda_root / "daxda_guard"),
        "tools": count_lines_in_dir(daxda_root / "tools"),
        "tests": count_lines_in_dir(daxda_root / "tests"),
        "apps": count_lines_in_dir(daxda_root / "apps"),
        "DUVAST_01": count_lines_in_dir(workspace_root / "DUVAST_01"),
        "DUVAST_01_v14_harness": count_lines_in_dir(workspace_root / "DUVAST_01_v14_harness"),
        "observer_intelligence": count_lines_in_dir(
            workspace_root / "DAXDA_SOLAR_ARK_2026" / "observer-intelligence"
        ),
        "manifold_RAID": count_lines_in_dir(
            workspace_root / "DAXDA_SOLAR_ARK_2026" / "manifold-RAID"
        ),
        "research/mind_and_ai/DAXDA_PARADOX_ATLAS": count_lines_in_dir(workspace_root / "research/mind_and_ai/DAXDA_PARADOX_ATLAS"),
        "research/physics_and_math/CL16_4_COASTAL_PROTECTION": count_lines_in_dir(workspace_root / "research/physics_and_math/CL16_4_COASTAL_PROTECTION"),
        "research/physics_and_math/CL16_4_TRANSMUTATION_ANALYSIS": count_lines_in_dir(
            workspace_root / "research/physics_and_math/CL16_4_TRANSMUTATION_ANALYSIS"
        ),
        "research/history_and_treasure/CL16_4_DA13_SYMBOLIC_OVERLAY_ANALYSIS": count_lines_in_dir(
            workspace_root / "research/history_and_treasure/CL16_4_DA13_SYMBOLIC_OVERLAY_ANALYSIS"
        ),
    }

    total_code_files = sum(v["code_files"] for v in subdirs.values())
    total_code_loc = sum(v["code_loc"] for v in subdirs.values())
    core_runtime_loc = (
        subdirs["daxda_engine"]["code_loc"]
        + subdirs["daxda_guard"]["code_loc"]
        + subdirs["tools"]["code_loc"]
        + subdirs["apps"]["code_loc"]
        + subdirs["DUVAST_01"]["code_loc"]
        + subdirs["observer_intelligence"]["code_loc"]
        + subdirs["manifold_RAID"]["code_loc"]
    )
    core_test_loc = subdirs["tests"]["code_loc"]

    # Federal registration manifest
    fed_path = daxda_root / "outputs" / "federal_registration_manifest.json"
    fed_info: Dict[str, Any] = {"exists": False}
    if fed_path.exists():
        fed = json.loads(fed_path.read_text(encoding="utf-8"))
        artifacts = fed.get("artifacts", [])
        certified = sum(1 for a in artifacts if a.get("exists"))
        fed_info = {
            "exists": True,
            "readiness_score": fed.get("readiness_score"),
            "prime_entity": fed.get("prime_awardee_partner", {}).get("entity_name"),
            "uei": fed.get("prime_awardee_partner", {}).get("uei"),
            "cage_code": fed.get("prime_awardee_partner", {}).get("cage_code"),
            "tech_entity": fed.get("technology_entity", {}).get("legal_name"),
            "ohio_doc": fed.get("technology_entity", {}).get("ohio_doc_number"),
            "ohio_filing": fed.get("technology_entity", {}).get("ohio_filing_number"),
            "artifacts_total": len(artifacts),
            "artifacts_present": certified,
        }

    # Latest DUVAST_01 report
    duv_reports = sorted(glob.glob(str(workspace_root / "DUVAST_01" / "reports" / "DUVAST-*.json")))
    duvast_latest: Dict[str, Any] = {"exists": False}
    if duv_reports:
        d = json.loads(Path(duv_reports[-1]).read_text(encoding="utf-8"))
        duvast_latest = {
            "exists": True,
            "report_file": Path(duv_reports[-1]).name,
            "session_id": d.get("session_id"),
            "timestamp_utc": d.get("timestamp_utc"),
            "v14_operation_count": d.get("v14_operation_count"),
            "total_tests_run": d.get("total_tests_run"),
            "total_passed": d.get("total_passed"),
            "mandatory_invariants_passed": d.get("mandatory_invariants_passed"),
            "final_session_state": d.get("final_session_state"),
            "final_verdict": d.get("final_verdict"),
        }

    # DUVAST v14 80-test harness report
    v14_rep_path = (
        workspace_root
        / "DUVAST_01_v14_harness"
        / "DUVAST_01_output"
        / "reports"
        / "FINAL_VALIDATION_REPORT.json"
    )
    duvast_v14: Dict[str, Any] = {"exists": False}
    if v14_rep_path.exists():
        d = json.loads(v14_rep_path.read_text(encoding="utf-8"))
        s = d.get("summary", {})
        duvast_v14 = {
            "exists": True,
            "session_id": d.get("session_id"),
            "generated_utc": d.get("generated_utc"),
            "final_status": d.get("final_status"),
            "tests_executed": s.get("tests_executed"),
            "passed": s.get("passed"),
            "failed": s.get("failed"),
        }

    # Fleet telemetry
    ft_path = daxda_root / "outputs" / "fleet_telemetry.json"
    fleet_info: Dict[str, Any] = {"exists": False}
    if ft_path.exists():
        ft = json.loads(ft_path.read_text(encoding="utf-8"))
        fleet_info = {
            "exists": True,
            "status": ft.get("status"),
            "uptime_seconds": ft.get("uptime_seconds"),
            "cycles_completed": ft.get("cycles_completed"),
            "agents_active": ft.get("agents_active"),
            "metrics": ft.get("metrics"),
            "last_updated_utc": ft.get("last_updated_utc"),
        }

    # Patents & USCO deposit
    patent_dir = workspace_root / "DAXDA-NEXTGEN" / "10_Documentation_Legal_Outreach" / "patents"
    patent_files = []
    if patent_dir.exists():
        for p in sorted(patent_dir.glob("PATENT_SPEC_*.md")):
            patent_files.append({"name": p.name, "size_bytes": p.stat().st_size})
    usco_deposit = (
        daxda_root
        / "docs"
        / "compliance"
        / "usco_deposit_package"
        / "DAXDA_USCO_SOURCE_CODE_DEPOSIT_50_PAGES.txt"
    )

    return {
        "codebase_breakdown": subdirs,
        "codebase_totals": {
            "authored_code_files": total_code_files,
            "authored_code_loc": total_code_loc,
            "core_runtime_loc": core_runtime_loc,
            "core_test_loc": core_test_loc,
        },
        "pytest": collect_pytest_count(daxda_root),
        "billing_ledger": audit_billing_ledger(daxda_root / "outputs" / "billing_ledger.db"),
        "federal_manifest": fed_info,
        "duvast_01_latest": duvast_latest,
        "duvast_v14_harness": duvast_v14,
        "fleet_telemetry": fleet_info,
        "ip_artifacts": {
            "patent_specs_count": len(patent_files),
            "patent_specs": patent_files,
            "usco_deposit_exists": usco_deposit.exists(),
            "usco_deposit_bytes": usco_deposit.stat().st_size if usco_deposit.exists() else 0,
        },
    }


def compute_replacement_cost(evidence: Dict[str, Any]) -> Dict[str, Any]:
    """
    Methodology 1: Replacement Cost / Cost-to-Recreate Floor (Asset Approach).

    Adjusts raw LOC for AI-assisted generation efficiency by pricing effective
    architectural & engineering replacement effort by subsystem plus IP/legal drafting.
    """
    core_loc = evidence["codebase_totals"]["core_runtime_loc"]
    test_loc = evidence["codebase_totals"]["core_test_loc"]

    subsystems = [
        {
            "component": "Core Geometric Algebra & Protocol Kernels (Cl(7,0)/Cl(16,4), 886-Op Nicole, C++/CUDA/Python)",
            "bear_usd": 850_000,
            "base_usd": 1_350_000,
            "bull_usd": 2_000_000,
            "basis": "Senior applied mathematician + systems/SIMD engineers (12-24 eng-months loaded)",
        },
        {
            "component": "DAXDA Guard PEP, Billing/Stripe/DePIN Infrastructure & Runtime",
            "bear_usd": 450_000,
            "base_usd": 750_000,
            "bull_usd": 1_150_000,
            "basis": f"Core engine + guard + tools ({core_loc:,} LOC across authored modules)",
        },
        {
            "component": "DUVAST-01 Verification Oracle, Harness & 715-Test Automated Suite",
            "bear_usd": 400_000,
            "base_usd": 650_000,
            "bull_usd": 950_000,
            "basis": f"Independent Cl(7,0) oracle, state machine, {test_loc:,} LOC test suite",
        },
        {
            "component": "NASA Analog Client, Space Academy Curriculum (1,800 MP), Observer & Solar Ark Offline",
            "bear_usd": 300_000,
            "base_usd": 500_000,
            "bull_usd": 800_000,
            "basis": "Domain engineering, NASA-STD-3001 firewall, EO 14423 14-course curriculum & HTML cockpits",
        },
        {
            "component": "Patent Specifications (3 Families), USCO Deposit & 14 Federal/DARPA/SBIR Packages",
            "bear_usd": 400_000,
            "base_usd": 650_000,
            "bull_usd": 950_000,
            "basis": "Patent counsel equivalent drafting + 8 federal/DARPA proposals + SAM/CAGE integration",
        },
        {
            "component": "MS Remyelination In-Silico Discovery Campaign & Clinical/FDA/Grant Dossiers",
            "bear_usd": 250_000,
            "base_usd": 400_000,
            "bull_usd": 650_000,
            "basis": "216-hr campaign, Investigator Brochure, CTD Module 2, NMSS & CMWF LOIs",
        },
    ]

    bear = sum(s["bear_usd"] for s in subsystems)
    base = sum(s["base_usd"] for s in subsystems)
    bull = sum(s["bull_usd"] for s in subsystems)

    return {
        "methodology": "Replacement Cost Floor (Asset Approach)",
        "subsystems": subsystems,
        "bear_usd": bear,
        "base_usd": base,
        "bull_usd": bull,
    }


def compute_market_comps_scorecard() -> Dict[str, Any]:
    """
    Methodology 2: Market Comparables & VC Scorecard (Market Approach).

    Benchmarked to 2024-2026 AI Security / Governance M&A transactions and
    2025-2026 Seed/Series A venture medians.
    """
    ma_comps = [
        {"company": "Protect AI", "acquirer": "Palo Alto Networks", "date": "Mid-2025", "deal_value_usd": 600_000_000, "note": "Reported $500M-$700M (~$634M-$700M); $109M raised; $400M prior Series B"},
        {"company": "Robust Intelligence", "acquirer": "Cisco", "date": "Sep 2024", "deal_value_usd": 400_000_000, "note": "$400M acquisition; $44M raised; AI validation & firewall"},
        {"company": "Lakera", "acquirer": "Check Point", "date": "Oct 2025", "deal_value_usd": 300_000_000, "note": "~$300M estimated; $30M raised; prompt-injection guardrails"},
        {"company": "CalypsoAI", "acquirer": "F5 Networks", "date": "Sep 2025", "deal_value_usd": 180_000_000, "note": "$180M all-cash ($145.2M net cash SEC); $43M raised; DoD + inference guardrails"},
    ]

    seed_benchmark_pre_money_usd = 30_000_000  # Anchor: $30M-$45M post-money AI security Seed median -> ~$30M pre-money

    scorecard_factors = [
        {
            "factor": "Core Technology, Deterministic Math Moat & Verification (Cl(7,0)/Cl(16,4), DUVAST-01)",
            "weight": 0.25,
            "bear_mult": 1.00,
            "base_mult": 1.25,
            "bull_mult": 1.50,
            "rationale": "Stronger algorithmic differentiation & deterministic latency (<0.35ms) than stochastic guardrail wrappers.",
        },
        {
            "factor": "IP Assets & Patent Defensibility",
            "weight": 0.15,
            "bear_mult": 0.55,
            "base_mult": 0.75,
            "bull_mult": 1.00,
            "rationale": "3 full patent specs & USCO code deposit prepared, but USPTO filing/prosecution receipts pending.",
        },
        {
            "factor": "Federal/Defense Pipeline & Contracting Vehicle (SAM.gov Prime Partner)",
            "weight": 0.20,
            "bear_mult": 0.65,
            "base_mult": 0.95,
            "bull_mult": 1.25,
            "rationale": "Active SAM/CAGE prime (American Milestone Inc), 14/14 certified artifacts, $26.3M-$31.9M DARPA/USSA pipeline.",
        },
        {
            "factor": "Commercial Traction & Audited GAAP Revenue",
            "weight": 0.20,
            "bear_mult": 0.05,
            "base_mult": 0.15,
            "bull_mult": 0.30,
            "rationale": "$0 audited external revenue; $57.5k issued unpaid invoices; $0.0032 metered test calls.",
        },
        {
            "factor": "Team Depth, Corporate Structure & Key-Person Risk",
            "weight": 0.10,
            "bear_mult": 0.30,
            "base_mult": 0.45,
            "bull_mult": 0.65,
            "rationale": "Single-founder architecture; no hired exec/sales team yet; Ohio LLC + SS-4 EIN pending vs Delaware C-Corp.",
        },
        {
            "factor": "Independent Third-Party Verification & Wet-Lab Proof",
            "weight": 0.10,
            "bear_mult": 0.25,
            "base_mult": 0.40,
            "bull_mult": 0.65,
            "rationale": "Self-hosted DUVAST passes 31/31 & 80/80, but external red-team audit & MS rat study pending.",
        },
    ]

    bear_score = sum(f["weight"] * f["bear_mult"] for f in scorecard_factors)
    base_score = sum(f["weight"] * f["base_mult"] for f in scorecard_factors)
    bull_score = sum(f["weight"] * f["bull_mult"] for f in scorecard_factors)

    return {
        "methodology": "Market Comparables & VC Scorecard (Market Approach)",
        "ma_comparables": ma_comps,
        "venture_benchmarks": {
            "ai_security_seed_post_money_median_range_usd": [30_000_000, 45_000_000],
            "ai_series_a_pre_money_median_usd": 60_300_000,
            "peer_pre_money_anchor_usd": seed_benchmark_pre_money_usd,
        },
        "scorecard_factors": scorecard_factors,
        "composite_multipliers": {
            "bear": round(bear_score, 4),
            "base": round(base_score, 4),
            "bull": round(bull_score, 4),
        },
        "bear_usd": round(seed_benchmark_pre_money_usd * bear_score),
        "base_usd": round(seed_benchmark_pre_money_usd * base_score),
        "bull_usd": round(seed_benchmark_pre_money_usd * bull_score),
    }


def compute_sotp_rnpv() -> Dict[str, Any]:
    """
    Methodology 3: Risk-Adjusted Sum-of-the-Parts (rNPV / Pipeline SOTP).

    Models four pillars:
      A. Core AI Governance & Defense PEP Platform
      B. Federal / DARPA / Space Academy Non-Dilutive Pipeline (8 programs)
      C. MS Remyelination Discovery Asset (MS-REF-GEN-0231) & Grants
      D. Applied Ecosystem Extensions (Solar Ark, Paradox Atlas, Cl(16,4) Coastal/Transmutation)
    """
    pillar_a = {
        "name": "Pillar A: Core Commercial AI Governance & Defense PEP Platform",
        "bear_usd": 4_000_000,
        "base_usd": 7_500_000,
        "bull_usd": 12_000_000,
        "note": "Standalone IP & commercial enterprise option value (EU AI Act, NIST AI 200-2, Cloud PEP).",
    }

    # Pillar B: Federal / DARPA / USSA Pipeline
    # Subcontract share = 0.85 (after American Milestone Inc prime contractor fee/admin)
    sub_share = 0.85
    mult_bear, mult_base, mult_bull = 1.50, 1.75, 2.00

    federal_programs = [
        {"id": "DARPA-PA-26-02-02", "name": "DARPA QBI Stage A (FTQC Decoding)", "gross_usd": 485_000, "p_bear": 0.12, "p_base": 0.25, "p_bull": 0.45},
        {"id": "DARPA-BAA-I2O", "name": "DARPA BAA AI Governance (ANSR / GARD)", "gross_usd": 6_500_000, "p_bear": 0.04, "p_base": 0.10, "p_bull": 0.20},
        {"id": "USSA-APEP-T1", "name": "USSA APEP Pilot Tranche 1 (NASA HERA/CHAPEA)", "gross_usd": 485_000, "p_bear": 0.10, "p_base": 0.20, "p_bull": 0.35},
        {"id": "USSA-APEP-T2", "name": "USSA APEP Pilot Tranche 2 (Cadet Cohort)", "gross_usd": 2_450_000, "p_bear": 0.04, "p_base": 0.10, "p_bull": 0.20},
        {"id": "DPA27BZ02-DV001", "name": "DARPA SBIR M01: HYPER-CAP (Ph I + II)", "gross_usd": 2_000_000, "p_bear": 0.08, "p_base": 0.15, "p_bull": 0.30},
        {"id": "DPA27BZ02-DV002", "name": "DARPA SBIR M02: AMCOM-DI (Ph I + II)", "gross_usd": 2_000_000, "p_bear": 0.08, "p_base": 0.15, "p_bull": 0.30},
        {"id": "DPA27BZ02-DV003", "name": "DARPA SBIR M03: Human Universal Remote", "gross_usd": 2_000_000, "p_bear": 0.06, "p_base": 0.12, "p_bull": 0.25},
        {"id": "DARPA-SN-27-15", "name": "DARPA Laguna BTO (D2F Solo TA2; $8.5M Ceiling)", "gross_usd": 2_850_000, "p_bear": 0.08, "p_base": 0.18, "p_bull": 0.35},
        {"id": "DARPA-PA-27-02", "name": "DARPA Protein Palace MXO (TEC-RAM)", "gross_usd": 7_500_000, "p_bear": 0.03, "p_base": 0.08, "p_bull": 0.16},
    ]

    fed_rows = []
    for prog in federal_programs:
        g = prog["gross_usd"]
        ev_bear = round(g * prog["p_bear"] * sub_share * mult_bear)
        ev_base = round(g * prog["p_base"] * sub_share * mult_base)
        ev_bull = round(g * prog["p_bull"] * sub_share * mult_bull)
        fed_rows.append({
            **prog,
            "ev_bear_usd": ev_bear,
            "ev_base_usd": ev_base,
            "ev_bull_usd": ev_bull,
        })

    pillar_b = {
        "name": "Pillar B: Federal / DARPA / Space Academy Non-Dilutive Pipeline",
        "subcontract_capture_rate": sub_share,
        "equity_value_multipliers": {"bear": mult_bear, "base": mult_base, "bull": mult_bull},
        "gross_pipeline_base_usd": sum(p["gross_usd"] for p in federal_programs),
        "gross_pipeline_ceiling_usd": sum(p["gross_usd"] for p in federal_programs) + (8_500_000 - 2_850_000),
        "programs": fed_rows,
        "bear_usd": sum(r["ev_bear_usd"] for r in fed_rows),
        "base_usd": sum(r["ev_base_usd"] for r in fed_rows),
        "bull_usd": sum(r["ev_bull_usd"] for r in fed_rows),
    }

    # Pillar C: MS Remyelination Discovery Portfolio & Grants
    ms_grants = [
        {"id": "NMSS-FF", "name": "NMSS Fast Forward Rat Study LOI (Core $295k / Exp $390k)", "gross_usd": 295_000, "p_bear": 0.10, "p_base": 0.20, "p_bull": 0.35},
        {"id": "CMWF-MS", "name": "Commonwealth Fund LOI (Core $4.85M / Exp $8.50M Net)", "gross_usd": 4_850_000, "p_bear": 0.03, "p_base": 0.08, "p_bull": 0.15},
    ]
    ms_grant_rows = []
    for gr in ms_grants:
        g = gr["gross_usd"]
        ms_grant_rows.append({
            **gr,
            "ev_bear_usd": round(g * gr["p_bear"] * 1.15),
            "ev_base_usd": round(g * gr["p_base"] * 1.25),
            "ev_bull_usd": round(g * gr["p_bull"] * 1.40),
        })

    ms_asset_option = {"bear_usd": 500_000, "base_usd": 1_500_000, "bull_usd": 3_500_000}
    pillar_c = {
        "name": "Pillar C: MS Remyelination Discovery Asset (MS-REF-GEN-0231) & Grants",
        "pre_in_vivo_ip_option": ms_asset_option,
        "grants": ms_grant_rows,
        "gross_grants_core_usd": sum(g["gross_usd"] for g in ms_grants),
        "gross_grants_expanded_usd": 390_000 + 8_500_000,
        "bear_usd": ms_asset_option["bear_usd"] + sum(r["ev_bear_usd"] for r in ms_grant_rows),
        "base_usd": ms_asset_option["base_usd"] + sum(r["ev_base_usd"] for r in ms_grant_rows),
        "bull_usd": ms_asset_option["bull_usd"] + sum(r["ev_bull_usd"] for r in ms_grant_rows),
        "post_in_vivo_poc_step_up_note": "If NMSS rat LPC study confirms in-vivo g-ratio & VEP restoration, asset value steps up to $15M-$50M+ licensing/spin-out range.",
    }

    # Pillar D: Applied Ecosystem Extensions
    pillar_d = {
        "name": "Pillar D: Applied Ecosystem & Archival IP (Solar Ark, Paradox Atlas, Cl(16,4) Coastal/Transmutation)",
        "bear_usd": 400_000,
        "base_usd": 1_000_000,
        "bull_usd": 2_000_000,
    }

    total_bear = pillar_a["bear_usd"] + pillar_b["bear_usd"] + pillar_c["bear_usd"] + pillar_d["bear_usd"]
    total_base = pillar_a["base_usd"] + pillar_b["base_usd"] + pillar_c["base_usd"] + pillar_d["base_usd"]
    total_bull = pillar_a["bull_usd"] + pillar_b["bull_usd"] + pillar_c["bull_usd"] + pillar_d["bull_usd"]

    return {
        "methodology": "Risk-Adjusted Sum-of-the-Parts (rNPV / Pipeline SOTP)",
        "pillar_a": pillar_a,
        "pillar_b": pillar_b,
        "pillar_c": pillar_c,
        "pillar_d": pillar_d,
        "bear_usd": total_bear,
        "base_usd": total_base,
        "bull_usd": total_bull,
    }


def compute_venture_dcf() -> Dict[str, Any]:
    """
    Methodology 4: Venture-Discounted 5-Year DCF (FY2027-FY2031).

    Anchored to Oct 2026 Business Plan 5-year FCF/EBITDA/ARR model with explicit
    execution realization haircuts, venture WACC, and survival probability.
    """
    plan_years = [
        {"year": 2027, "t": 1, "arr_usd": 2_400_000, "ebitda_usd": -1_220_000, "fcf_usd": -1_450_000},
        {"year": 2028, "t": 2, "arr_usd": 9_400_000, "ebitda_usd": 750_000, "fcf_usd": 450_000},
        {"year": 2029, "t": 3, "arr_usd": 28_600_000, "ebitda_usd": 7_300_000, "fcf_usd": 5_800_000},
        {"year": 2030, "t": 4, "arr_usd": 68_400_000, "ebitda_usd": 23_200_000, "fcf_usd": 18_500_000},
        {"year": 2031, "t": 5, "arr_usd": 142_000_000, "ebitda_usd": 55_300_000, "fcf_usd": 44_200_000},
    ]

    scenarios_cfg = {
        "bear": {"realization": 0.20, "wacc": 0.45, "term_ebitda_mult": 6.0, "survival_prob": 0.35},
        "base": {"realization": 0.45, "wacc": 0.35, "term_ebitda_mult": 9.0, "survival_prob": 0.55},
        "bull": {"realization": 0.80, "wacc": 0.28, "term_ebitda_mult": 12.0, "survival_prob": 0.75},
    }

    results: Dict[str, Any] = {}
    for name, cfg in scenarios_cfg.items():
        r = cfg["wacc"]
        real = cfg["realization"]
        pv_fcfs = 0.0
        yearly = []
        for row in plan_years:
            # Negative Y1 burn is not shrunk linearly below 50% (fixed engineering burn floor)
            adj_fcf = row["fcf_usd"] * (max(real, 0.50) if row["fcf_usd"] < 0 else real)
            df = 1.0 / ((1.0 + r) ** row["t"])
            pv = adj_fcf * df
            pv_fcfs += pv
            yearly.append({
                "year": row["year"],
                "adj_arr_usd": round(row["arr_usd"] * real),
                "adj_fcf_usd": round(adj_fcf),
                "pv_fcf_usd": round(pv),
            })

        y5_ebitda = plan_years[-1]["ebitda_usd"] * real
        terminal_val = y5_ebitda * cfg["term_ebitda_mult"]
        pv_terminal = terminal_val / ((1.0 + r) ** 5)
        unadjusted_ev = pv_fcfs + pv_terminal
        risk_adjusted_ev = unadjusted_ev * cfg["survival_prob"]

        results[name] = {
            **cfg,
            "yearly_projections": yearly,
            "pv_fcfs_usd": round(pv_fcfs),
            "y5_adj_ebitda_usd": round(y5_ebitda),
            "terminal_value_usd": round(terminal_val),
            "pv_terminal_usd": round(pv_terminal),
            "unadjusted_ev_usd": round(unadjusted_ev),
            "risk_adjusted_ev_usd": round(risk_adjusted_ev),
        }

    return {
        "methodology": "Venture-Discounted 5-Year DCF (FY2027-FY2031)",
        "scenarios": results,
        "bear_usd": results["bear"]["risk_adjusted_ev_usd"],
        "base_usd": results["base"]["risk_adjusted_ev_usd"],
        "bull_usd": results["bull"]["risk_adjusted_ev_usd"],
    }


def reconcile_historical_and_sovereign() -> Dict[str, Any]:
    """
    Methodology 5: Exact Reconciliation of Oct 2026 Seed Package &
    Nov 27, 2026 Sovereign Capitalization Schedule.
    """
    # Oct 2026 math check
    teaser_raise = 3_500_000
    teaser_post = 18_000_000
    cap_table_post = 20_000_000
    cap_table_shares = 13_793_103
    cap_table_seed_shares = 2_413_793
    cap_table_price = 1.45

    # Nov 27 Sovereign Schedule
    sov_alloc = 33_000_000
    sov_pct = 0.175
    sov_implied_post = sov_alloc / sov_pct
    sov_implied_pre = sov_implied_post - sov_alloc

    # $1.5B Sovereign Acquisition Option: $115M/yr FY2027..FY2039 (13 yrs = $1,495M) + $5M reconciliation in Y13
    cashflows = [115_000_000.0] * 12 + [120_000_000.0]
    nominal_total = sum(cashflows)
    npv_table = {}
    for rate in (0.05, 0.08, 0.10, 0.12, 0.15):
        npv = sum(cf / ((1.0 + rate) ** t) for t, cf in enumerate(cashflows, start=1))
        npv_table[f"{int(rate * 100)}%"] = round(npv, 2)

    return {
        "oct_2026_seed_audit": {
            "business_plan_teaser": {
                "raise_usd": teaser_raise,
                "pre_money_usd": 14_500_000,
                "post_money_usd": teaser_post,
                "stated_equity_pct": 17.50,
                "actual_math_equity_pct": round((teaser_raise / teaser_post) * 100.0, 2),
                "note": "Arithmetic mismatch in Oct teaser/memo: $3.5M / $18.0M = 19.44%, not 17.50%.",
            },
            "cap_table_model": {
                "raise_usd": teaser_raise,
                "pre_money_usd": 16_500_000,
                "post_money_usd": cap_table_post,
                "share_price_usd": cap_table_price,
                "total_shares": cap_table_shares,
                "seed_shares": cap_table_seed_shares,
                "actual_math_equity_pct": round((cap_table_seed_shares / cap_table_shares) * 100.0, 2),
                "note": "Exact arithmetic match: $3.5M / $20.0M = 17.50% (13,793,103 * $1.45 = $20.0M).",
            },
        },
        "nov_27_2026_sovereign_schedule": {
            "minority_integration_allocation_usd": sov_alloc,
            "minority_economic_pct": 17.50,
            "minority_voting_pct": 8.75,
            "founder_voting_pct": 91.25,
            "implied_post_money_usd": round(sov_implied_post, 2),
            "implied_pre_money_usd": round(sov_implied_pre, 2),
            "classification": "STRATEGIC_SOVEREIGN_ASK_NOT_CURRENT_PRE_REVENUE_VC_CLEARING_PRICE",
        },
        "sovereign_buyout_option_1_5b": {
            "nominal_total_usd": nominal_total,
            "schedule": "$115M/yr for FY2027-FY2038 + $120M in FY2039 ($5M Y13 reconciliation)",
            "present_value_by_discount_rate": npv_table,
            "risk_adjusted_pv_at_10pct_and_5pct_prob": round(npv_table["10%"] * 0.05, 2),
            "risk_adjusted_pv_at_10pct_and_10pct_prob": round(npv_table["10%"] * 0.10, 2),
        },
    }


def compute_blended_valuation(
    m1: Dict[str, Any],
    m2: Dict[str, Any],
    m3: Dict[str, Any],
    m4: Dict[str, Any],
) -> Dict[str, Any]:
    """Compute composite blended pre-money fair market valuation as of Nov 30, 2026."""
    weights = {
        "market_comps_scorecard": 0.35,
        "sotp_rnpv": 0.30,
        "venture_dcf": 0.25,
        "replacement_cost_floor": 0.10,
    }
    bear = round(
        weights["market_comps_scorecard"] * m2["bear_usd"]
        + weights["sotp_rnpv"] * m3["bear_usd"]
        + weights["venture_dcf"] * m4["bear_usd"]
        + weights["replacement_cost_floor"] * m1["bear_usd"]
    )
    base = round(
        weights["market_comps_scorecard"] * m2["base_usd"]
        + weights["sotp_rnpv"] * m3["base_usd"]
        + weights["venture_dcf"] * m4["base_usd"]
        + weights["replacement_cost_floor"] * m1["base_usd"]
    )
    bull = round(
        weights["market_comps_scorecard"] * m2["bull_usd"]
        + weights["sotp_rnpv"] * m3["bull_usd"]
        + weights["venture_dcf"] * m4["bull_usd"]
        + weights["replacement_cost_floor"] * m1["bull_usd"]
    )

    milestone_ladder = [
        {"stage": "Stage 0 (Today - Nov 30, 2026): Pre-Revenue, Self-Verified Tech & Federal Readiness", "pre_money_range_usd": [bear, bull], "midpoint_usd": base},
        {"stage": "Stage 1 (30-90 Days): USPTO Provisionals Filed + USCO Registered + 1st DARPA Award ($485k-$2.85M)", "pre_money_range_usd": [28_000_000, 45_000_000], "midpoint_usd": 36_500_000},
        {"stage": "Stage 2 (6-12 Mos): $1.5M-$3.0M Contracted ARR / NASA SAA Live + Independent Red-Team Audit", "pre_money_range_usd": [55_000_000, 85_000_000], "midpoint_usd": 70_000_000},
        {"stage": "Stage 3 (12-18 Mos): Series A Scale ($8M-$10M ARR) + MS-REF-GEN-0231 Rat In-Vivo PoC", "pre_money_range_usd": [120_000_000, 200_000_000], "midpoint_usd": 160_000_000},
        {"stage": "Stage 4 (Strategic / Sovereign): Hyperscaler M&A or Sovereign Buyout Path", "pre_money_range_usd": [300_000_000, 1_500_000_000], "midpoint_usd": 600_000_000},
    ]

    return {
        "valuation_date": "2026-11-30",
        "basis": "Pre-Money Fair Market Enterprise Value (100% DAXDA AI, LLC / DAXDA Technologies)",
        "weights": weights,
        "blended_fair_market_value_usd": {
            "bear": bear,
            "base": base,
            "bull": bull,
        },
        "comparison_vs_oct_2026_cap_table_pre_money_usd": 16_500_000,
        "base_uplift_vs_oct_2026_pct": round(((base - 16_500_000) / 16_500_000) * 100.0, 2),
        "milestone_step_up_ladder": milestone_ladder,
    }


def fmt_m(val: float) -> str:
    return f"${val / 1_000_000:,.2f}M"


def main() -> int:
    workspace_root, daxda_root = resolve_roots()
    evidence = audit_workspace_evidence(workspace_root, daxda_root)
    m1 = compute_replacement_cost(evidence)
    m2 = compute_market_comps_scorecard()
    m3 = compute_sotp_rnpv()
    m4 = compute_venture_dcf()
    m5 = reconcile_historical_and_sovereign()
    blended = compute_blended_valuation(m1, m2, m3, m4)

    report = {
        "schema_version": "1.0.0",
        "generated_at_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
        "entity": "DAXDA AI, LLC / DAXDA Technologies",
        "founder": "Nicole Bess",
        "prime_federal_partner": "AMERICAN MILESTONE INC (UEI: MXEFU6TQJUB9 | CAGE: 214X7)",
        "workspace_evidence": evidence,
        "methodologies": {
            "1_replacement_cost_floor": m1,
            "2_market_comps_scorecard": m2,
            "3_sotp_rnpv": m3,
            "4_venture_dcf": m4,
            "5_historical_and_sovereign_reconciliation": m5,
        },
        "blended_valuation_summary": blended,
    }

    out_path = daxda_root / "outputs" / "daxda_valuation_2026_11_30.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(report, indent=2), encoding="utf-8")

    print("=" * 78)
    print("DAXDA UPDATED VALUATION SUMMARY (AS OF NOVEMBER 30, 2026)")
    print("=" * 78)
    print(f"Authored Code: {evidence['codebase_totals']['authored_code_files']} files | {evidence['codebase_totals']['authored_code_loc']:,} LOC")
    print(f"Pytest Collected: {evidence['pytest'].get('collected_tests')} tests | DUVAST-01: {evidence['duvast_01_latest'].get('total_passed')}/{evidence['duvast_01_latest'].get('total_tests_run')} ({evidence['duvast_01_latest'].get('final_session_state')})")
    print(f"Federal Readiness: {evidence['federal_manifest'].get('artifacts_present')}/{evidence['federal_manifest'].get('artifacts_total')} artifacts | Prime: {evidence['federal_manifest'].get('prime_entity')}")
    print(f"GAAP Audited External Revenue: ${evidence['billing_ledger']['gaap_verified_external_arr_usd']:,.2f} ({evidence['billing_ledger']['revenue_classification']})")
    print("-" * 78)
    print(f"{'Methodology':<44} {'Bear':>10} {'Base':>10} {'Bull':>10}")
    print("-" * 78)
    print(f"{'1. Replacement Cost Floor (10%)':<44} {fmt_m(m1['bear_usd']):>10} {fmt_m(m1['base_usd']):>10} {fmt_m(m1['bull_usd']):>10}")
    print(f"{'2. Market Comps & VC Scorecard (35%)':<44} {fmt_m(m2['bear_usd']):>10} {fmt_m(m2['base_usd']):>10} {fmt_m(m2['bull_usd']):>10}")
    print(f"{'3. Risk-Adjusted SOTP / Pipeline rNPV (30%)':<44} {fmt_m(m3['bear_usd']):>10} {fmt_m(m3['base_usd']):>10} {fmt_m(m3['bull_usd']):>10}")
    print(f"{'4. Venture-Discounted 5-Yr DCF (25%)':<44} {fmt_m(m4['bear_usd']):>10} {fmt_m(m4['base_usd']):>10} {fmt_m(m4['bull_usd']):>10}")
    print("-" * 78)
    b = blended["blended_fair_market_value_usd"]
    print(f"{'BLENDED FAIR MARKET PRE-MONEY VALUE':<44} {fmt_m(b['bear']):>10} {fmt_m(b['base']):>10} {fmt_m(b['bull']):>10}")
    print("=" * 78)
    print(f"Vs. Oct 2026 Cap Table ($16.50M Pre-Money): {blended['base_uplift_vs_oct_2026_pct']:+.2f}% (Base)")
    print(f"Nov 27 Strategic/Sovereign Ask ($33M / 17.5%): $188.57M Post-Money ($155.57M Pre-Money)")
    print(f"$1.5B 13-Yr Sovereign Buyout Option PV (@10%): {fmt_m(m5['sovereign_buyout_option_1_5b']['present_value_by_discount_rate']['10%'])}")
    print(f"JSON written to: {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
