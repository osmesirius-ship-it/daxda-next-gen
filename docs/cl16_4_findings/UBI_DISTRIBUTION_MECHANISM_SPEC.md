<!--
Copyright 2024-2026 Nicole Bess
SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial

Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
OR a separately executed formal Commercial License Contract with Nicole Bess.
See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.
-->

`# DAXDA NextGen — Closed UBI / Citizen Dividend Distribution Specification

**Version:** 1.0  
**Status:** Implemented in `tools/daxda_treasury_custodian.py`  
**Resolves:** V14.1 UBI Audit `S04 Closure (3 eqs vs 5 unknowns)` & all 11 UBI implementation questions

---

## 1. End-to-End Value Flow

```text
AI / DePIN Production Layer (Enterprise Governance SaaS + io.net / Bittensor / Render / Akash)
        │
        ▼  (Verified external USD settlement via Stripe Treasury / Federal EFT)
Value-Capture Layer (Verified Epoch Revenue R_t; Merkle-sealed work receipts)
        │
        ▼  (AI Operator Plane: PROPOSAL-ONLY — zero custody or payout authority)
Governance Layer (DAXDA Cl(16,4) Audit + Deterministic 5-Equation Policy Engine)
        │
        ▼  (Independent Custodian Plane: Multi-Custodian Human Approval + SHA-256 Hash Chain)
Independent Treasury Ledger (`independent_treasury_ledger.db`)
        ├──► Operating & Founder Treasury   (α_ops · R_t)
        ├──► Hardware Expansion CapEx Pool  (α_hw  · R_t)
        ├──► UBI Stabilization Reserve      (α_stab · R_t − D_t + dust_t)
        └──► Citizen Dividend (UBI) Pool    (α_ubi · R_t + D_t − dust_t) ──► Verified Recipients (p_t each)
```

---

## 2. Mathematical Closure (5 Equations for 5 Unknowns)

The prior V14.1 audit flagged `S04 Closure (3 eqs vs 5 unknowns)`. Every distribution epoch $t$ is now fully determined by exogenous verified inputs $(R_t, N_t, B_{t-1}, \text{CPI}_t/\text{CPI}_0)$ and custodian-governed policy weights $(\alpha_{\text{ops}}, \alpha_{\text{hw}}, \alpha_{\text{stab}}, \alpha_{\text{ubi}}, P_{\text{floor}})$ subject to:

$$\alpha_{\text{ops}} + \alpha_{\text{hw}} + \alpha_{\text{stab}} + \alpha_{\text{ubi}} = 1, \quad \alpha_i \ge 0$$

### Default Policy Parameters
- $\alpha_{\text{ops}} = 0.25$ (25% Operating & Governance Treasury)
- $\alpha_{\text{hw}} = 0.15$ (15% Hardware Expansion / DePIN CapEx Pool)
- $\alpha_{\text{stab}} = 0.10$ (10% UBI Stabilization Reserve)
- $\alpha_{\text{ubi}} = 0.50$ (50% Citizen Dividend / UBI Pool)
- $P_{\text{floor}} = \$10.00$ USD base floor per recipient per epoch (indexed to CPI-U)
- `cadence = "MONTHLY"` (settlement epoch)
- `currency_rail = "USD_STRIPE_TREASURY_EFT"`
- `min_custodian_approvals = 2` (2-of-N human custodian threshold for policy changes and UBI epoch settlement)

### The 5 Closed Equations
1. **Operating & CapEx Allocations:**
   $$O_t = \alpha_{\text{ops}} R_t, \qquad H_t = \alpha_{\text{hw}} R_t$$
2. **Stabilization Reserve Inflow:**
   $$S_t = \alpha_{\text{stab}} R_t$$
3. **Gross UBI Pool:**
   $$U_t^{\text{gross}} = \alpha_{\text{ubi}} R_t$$
4. **Inflation-Adjusted Floor & Fail-Closed Shortfall Drawdown:**
   $$P_{\text{floor},t} = P_{\text{floor}} \cdot \frac{\text{CPI}_t}{\text{CPI}_0}, \qquad U_t^{\text{floor}} = N_t \cdot P_{\text{floor},t}$$
   $$D_t = \begin{cases} 0 & \text{if } U_t^{\text{gross}} \ge U_t^{\text{floor}} \\ \min\!\big(B_{t-1},\; U_t^{\text{floor}} - U_t^{\text{gross}}\big) & \text{if } U_t^{\text{gross}} < U_t^{\text{floor}} \end{cases}$$
   $$U_t = U_t^{\text{gross}} + D_t$$
   *Strict Solvency Invariant:* $U_t$ can never exceed verified external revenue plus existing settled reserve cash ($U_t \le U_t^{\text{gross}} + B_{t-1}$). If both revenue and the reserve are insufficient to meet $U_t^{\text{floor}}$, payouts scale pro-rata with zero deficit spending or money creation.
5. **Equal Per-Recipient Dividend & Sub-Cent Dust Conservation:**
   $$p_t = \begin{cases} \dfrac{\lfloor 100 \cdot (U_t / N_t) \rfloor}{100} & \text{if } N_t > 0 \\ 0 & \text{if } N_t = 0 \end{cases}$$
   $$\text{dust}_t = U_t - N_t \cdot p_t, \qquad B_t = B_{t-1} + S_t - D_t + \text{dust}_t$$
   Every cent is conserved: $O_t + H_t + (B_t - B_{t-1}) + N_t p_t = R_t$.

---

## 3. Direct Answers to the 11 UBI Design Questions

1. **Who receives it?** Verified unique individuals enrolled in `ubi_recipients` (`status = 'ACTIVE'`), deduplicated via unique cryptographic `identity_proof_hash` (1-person-1-share Sybil resistance). Enrollment requires explicit custodian/verifier sign-off.
2. **How much?** Exactly $p_t = \lfloor 100 \cdot U_t / N_t \rfloor / 100$ USD per active recipient per epoch (Equation 5), backed 100% by verified settled revenue plus bounded stabilization drawdown.
3. **How frequently?** Monthly settlement epochs (`cadence = 'MONTHLY'`), configurable only by multi-custodian policy update.
4. **What is the funding source?** Verified external USD revenue from DAXDA enterprise AI governance billing, DePIN compute broker sweeps (`io.net`, `Bittensor`, `Render`, `Akash`), and commercial/federal contracts—never unbacked token minting or local CPU estimates.
5. **What percentage of AI-generated economic value is distributed?** Default **50%** directly to the Citizen Dividend Pool (`alpha_ubi = 0.50`) + **10%** to the UBI Stabilization Reserve (`alpha_stab = 0.10`), for **60% total public dividend commitment**, with **40%** retained for operations (`25%`) and hardware CapEx (`15%`).
6. **Who controls the treasury?** Independent human custodians via `IndependentTreasuryCustodian` with a `min_custodian_approvals` multi-custodian quorum (default `2` distinct custodians) and an append-only SHA-256 hash-chained ledger.
7. **Can DAXDA itself change the distribution rule?** **No.** `update_ubi_policy()` requires distinct human custodian approvals meeting `min_custodian_approvals` and rejects AI operator identities. Policy revisions are hashed and recorded with custodian attribution.
8. **What prevents an AI system from allocating money to itself or its operators?**
   - AI operators run in **proposal-only** mode (`propose_ubi_epoch_distribution()` never mutates balances).
   - `outbound_disbursements_enabled` remains `False` at the automated software layer.
   - `approve_ubi_epoch_distribution()` fails closed unless: (a) distinct human custodians $\ge$ `min_custodian_approvals`, (b) a verified `external_settlement_ref` is supplied, and (c) `verified_external_usd >= verified_revenue_usd`.
   - `ALLOWED_ACCOUNTS` is hardcoded, and `verify_chain()` detects any direct SQLite tampering.
9. **What happens during a revenue shortfall?** Equation 4 automatically draws down up to $\min(B_{t-1}, U_t^{\text{floor}} - U_t^{\text{gross}})$ from `tenant-ubi-stabilization-reserve` to defend the inflation-adjusted floor. If the reserve is depleted, payouts automatically scale pro-rata to available verified cash—never incurring debt.
10. **Is the payment inflation-adjusted?** **Yes.** The floor payout $P_{\text{floor},t}$ is indexed to the epoch's CPI ratio ($\text{CPI}_t / \text{CPI}_0$), stored on every epoch record for auditability.
11. **Is it cash, a digital currency, a dividend, or access to services?** A **USD-denominated Citizen Dividend** settled via regulated external rails (`USD_STRIPE_TREASURY_EFT` by default, with per-recipient `payout_rail` metadata and a deterministic SHA-256 `payout_merkle_root` so every recipient can independently verify their inclusion and exact payout amount).
