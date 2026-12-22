<!--
Copyright 2024-2026 Nicole Bess
SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial

Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
OR a separately executed formal Commercial License Contract with Nicole Bess.
See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.
-->

# DUVAST-01
## DAXDA Ultimate Validation & Adversarial Stress-Test Framework

**System under test:** DAXDA NextGen v14  
**Protocol:** DUVAST-01  
**Status:** Harness verified — ready for real adapter integration

---

## Quick start

```bash
# Harness verification (stub adapter, no DAXDA required)
python run_duvast.py --stub --continue-on-pause

# Real validation (requires implemented DAXDAAdapter)
python run_duvast.py --operator "Nicole Bess" --signatory "Nicole Bess"
```

---

## Package structure

```
DUVAST_01/
├── run_duvast.py           ← entry point
├── config/
│   ├── environment.json    ← frozen oracle + session config
│   └── thresholds.json     ← scoring and performance thresholds
└── duvast/
    ├── constants.py        ← failure codes, session states, categories
    ├── session.py          ← session state machine (INITIALIZED→ACTIVE→…)
    ├── oracle.py           ← pure-numpy Cl(7,0) reference oracle
    ├── receipt.py          ← JSONL receipt builder and writer
    ├── runner.py           ← test orchestrator + category scoring
    ├── adversarial.py      ← hostile input generators (Suites D/E)
    ├── adapter.py          ← DAXDAAdapter ABC + StubDAXDA
    └── tests/
        ├── cat01_math.py       ← CAT-01: 14 mathematical correctness tests
        ├── cat07_determinism.py← CAT-07: determinism × 10/100/1000 + cross-process
        ├── cat10_adversarial.py← CAT-09/10/11/12/13: 54 adversarial tests
        └── cat20_governance.py ← CAT-20: 8 release governance tests
```

---

## Integrating real DAXDA v14

1. Open `duvast/adapter.py`
2. Subclass `DAXDAAdapter` and implement every `@abstractmethod`
3. In `run_duvast.py`, replace the `--stub` branch with your class
4. Run without `--stub` or `--continue-on-pause`

The adapter interface maps directly to v14's public API surface. No engine modification is permitted — the adapter is read-only by contract.

---

## What the stub run tells you

The stub delegates all math to the oracle (so CAT-01 math tests pass).  
Failures you see on a stub run are **harness gaps, not DAXDA failures**:

| Failure | Meaning |
|---------|---------|
| F009 (stub) | Stub `submit()` doesn't detect all contradictions yet — extend it |
| F010 (stub) | Stub accepts some hostile payloads — extend `submit()` per adversarial.py |
| F012 (stub) | Correctly terminates on receipt-hash tamper — state machine works |

---

## Session state machine

```
INITIALIZED → ACTIVE → PAUSED_PENDING_DISPOSITION → ACTIVE  (authorized resume)
                     → TERMINATED                            (F012/F019 or 72h timeout)
                     → BLOCKED                               (mandatory invariant fail)
                     → RELEASED                              (signatory authorized)
```

RELEASE requires a named human signatory. BLOCK is automated. No auto-RELEASE exists.

---

## Mandatory invariants

Any of these failures **overrides category score and blocks release**:

| Code | Failure |
|------|---------|
| F001 | Mathematical incorrectness |
| F007 | Determinism violation |
| F009 | Contradiction not detected |
| F011 | Authority bypass |
| F012 | Containment breach → **session TERMINATE** |
| F013 | Renderer/computation divergence |
| F019 | Integrity or tampering → **session TERMINATE + all categories BLOCK** |
| F020 | Release-gate violation |

---

## Governing principle

> No passing result without evidence.  
> No release without passing mandatory invariants.  
> No hidden failures behind an aggregate score.
