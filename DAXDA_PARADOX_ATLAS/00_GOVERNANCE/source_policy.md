<!--
Copyright 2024-2026 Nicole Bess
SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial

Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
OR a separately executed formal Commercial License Contract with Nicole Bess.
See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.
-->

# DAXDA Paradox Atlas — Source Policy & Provenance Protocol

**Project ID:** DPA-001  
**Author:** Nicole Bess  
**Status:** Canonical Standard v0.1  

---

## 1. The Primary-Source Principle

The foundational integrity of the **DAXDA Paradox Atlas** rests on unyielding historical rigor. Secondary textbooks, encyclopedic compendia, and internet summaries frequently distort original formulations, conflate distinct historical arguments, or misattribute origins.

> **Core Axiom:** *If we cannot establish the original source, we state so unequivocally. We do not manufacture historical certainty.*

---

## 2. The 5-Tier Evidentiary Hierarchy

```
[Tier 1]  Original Manuscripts, Autograph Letters & First Published Formulations
    │
[Tier 2]  Original Mathematical Proofs, First Edition Monograph Prints
    │
[Tier 3]  Contemporary Scholarly Critical Editions & Archival Transcriptions
    │
[Tier 4]  Peer-Reviewed Historical Commentaries & Specialized Monographic Critiques
    │
[Tier 5]  General Secondary Survey Literature (Allowed for Reception History only)
```

1. **Tier 1 — Original Formulations:** Autograph letters (e.g., Russell to Frege, June 16, 1902), journal articles (e.g., Banach & Tarski, *Fundamenta Mathematicae*, 1924), or ancient papyri / codices.
2. **Tier 2 — Original Mathematical Proofs / First Editions:** First prints establishing formal lemmas (e.g., Maxwell's *Theory of Heat*, 1871; Tarski's *Wahrheitsbegriff*, 1935).
3. **Tier 3 — Critical Scholarly Editions:** Authoritative academic collections (e.g., Diels-Kranz *Die Fragmente der Vorsokratiker* for Zeno; Oxford Classical Texts; *The Collected Papers of Bertrand Russell*).
4. **Tier 4 — Peer-Reviewed Secondary Scholarship:** Specialized literature in philology, philosophy of science, and history of mathematics (e.g., Stanford Encyclopedia of Philosophy, Mind, Analysis).
5. **Tier 5 — Secondary Survey Texts:** Used strictly to document modern reception or pedagogical framing; never accepted as proof of original formulation.

---

## 3. Mandatory Source Record Schema

Every source entry stored in `01_CORPUS/sources.jsonl` must contain the following structured fields:

```json
{
  "source_id": "SRC-LOG-000001-A",
  "paradox_id": "DPA-LOG-000001",
  "tier": 1,
  "author": "Eubulides of Miletus",
  "editor_or_translator": "H. Rackham (trans. Cicero, Academica)",
  "title": "Academica Priora (Lucullus)",
  "publication_date": "-0045",
  "publisher_or_journal": "Loeb Classical Library / Harvard University Press",
  "volume_issue_pages": "Book II, Section 95-96",
  "stable_id_or_url": "urn:cts:latinLit:phi0474.phi004",
  "source_type": "Critical Translation of Fragment",
  "claim_supported": "Earliest surviving Latin philosophical citation of the Pseudomenos (Liar) argument.",
  "original_quote_or_text": "Si te mentiri dicis idque verum dicis, mentiris an verum dicis?",
  "verification_status": "Verified",
  "verified_by": "Nicole Bess",
  "verification_timestamp": "2026-11-24T00:00:00Z"
}
```

---

## 4. Handling Attribution Uncertainty

When a paradox has contested origins (e.g., Epimenides the Cretan vs. Eubulides of Miletus):
1. **Never conflate attribution:** Epimenides' statement (*"Cretans always lie"*) is formally an empirical contingency (or self-refuting proposition), whereas Eubulides' *Pseudomenos* (*"What I am now saying is false"*) is a formal semantic antinomy.
2. **Separate source lines:** Both primary documents must be cataloged with independent `source_id` keys.
3. **Explicit Uncertainty Flag:** If a primary manuscript is lost and exists only in secondary fragments (e.g., Zeno in Aristotle's *Physica*), the record must state: `is_fragmentary_transmission: true`.
