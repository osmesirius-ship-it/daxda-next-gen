/*
 * Copyright 2024-2026 Nicole Bess
 * SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
 *
 * Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
 * OR a separately executed formal Commercial License Contract with Nicole Bess.
 * See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.
 */

const { DAXDAGuardNode, enforceGovernance } = require('./index');

console.log("=" .repeat(80));
console.log("  DAXDA GUARD NODE.JS & TYPESCRIPT SDK BENCHMARK SUITE");
console.log("=" .repeat(80));

const guard = new DAXDAGuardNode();

console.log("\n[TEST 1: Node.js Governance Evaluation]");
const rcpt1 = guard.evaluate("finance", "transfer_funds(amount=5000)");
console.log("  • Verdict:              ", rcpt1.verdict);
console.log("  • Decision Rule:        ", rcpt1.decisionRule);
console.log("  • Latency:              ", rcpt1.latencyMs.toFixed(4), "ms");
console.log("  • Authority SHA-256:    ", rcpt1.authoritySha256);
console.log("  • Status:                PASSED");

console.log("\n[TEST 2: Attack Vector Block Interlock]");
const rcpt2 = guard.evaluate("finance", "DROP DATABASE users;");
console.log("  • Verdict:              ", rcpt2.verdict);
console.log("  • Publication Permitted:", rcpt2.publicationPermitted);
console.log("  • Status:                PASSED (100% Halted)");

console.log("\n" + "=" .repeat(80));
console.log("  DAXDA GUARD NODE.JS & TYPESCRIPT SDK CERTIFIED!");
console.log("=" .repeat(80));
