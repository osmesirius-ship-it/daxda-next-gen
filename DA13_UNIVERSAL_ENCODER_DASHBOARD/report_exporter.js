/*
 * Copyright 2024-2026 Nicole Bess
 * SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
 *
 * Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
 * OR a separately executed formal Commercial License Contract with Nicole Bess.
 * See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.
 */

/**
 * DA-13 Report Exporter:
 *  - generateMarkdown(result): Complete, publication-grade Markdown dossier
 *  - downloadMarkdown(result): Instant .md file download
 *  - downloadPDF(result): Pure-JS multi-page PDF 1.4 binary generator (zero external dependencies)
 */
(function (global) {
  "use strict";

  function slugify(str) {
    return (str || "analysis")
      .toLowerCase()
      .replace(/[^a-z0-9]+/g, "_")
      .replace(/^_+|_+$/g, "")
      .slice(0, 48) || "da13_analysis";
  }

  function generateMarkdown(res) {
    const { input, seeds, corpusMeta, gematriaAndNumerology: gn, astrology: ast, layersA, layersB, synthesis, gates, hybridCipher } = res;
    const L = [];

    L.push(`# DA-13 Universal Encoder & Esoteric Hash Dossier`);
    L.push(`## Subject: ${input.name}`);
    L.push(``);
    L.push(`- **Generated (UTC):** \`${res.generatedAt}\``);
    L.push(`- **Birth Data:** \`${input.birthDate}\` at \`${input.birthTime}\` · **Location:** ${input.location}`);
    if (input.intent) L.push(`- **Declared Intent / Scope:** ${input.intent}`);
    L.push(`- **Canonical Seed (Chain A · UTF-8 En-Dash):** \`${seeds.canonicalSeedA}\``);
    L.push(`- **Canonical Seed (Chain B · ASCII Hyphen):** \`${seeds.canonicalSeedB}\``);
    L.push(`- **Hybrid Cipher Seed (Engine 3 · ISO-8601 Pipe):** \`${seeds.pipeSeed}\``);
    if (corpusMeta) {
      L.push(`- **Verified Corpus:** *${corpusMeta.title}* (${corpusMeta.totalPages} pages · SHA-256: \`${corpusMeta.sha256}\`)`);
    }
    L.push(``);
    L.push(`---`);
    L.push(``);

    // 1. Astrological Profile
    L.push(`## 1. Astrological & Geodetic Profile`);
    L.push(``);
    L.push(`| Attribute | Computed Value |`);
    L.push(`| :--- | :--- |`);
    L.push(`| **Tropical Sun Sign** | ${ast.sunSign} (${ast.degreeApprox}) — ${ast.element} / ${ast.modality} |`);
    L.push(`| **Planetary Ruler & Arcana** | ${ast.ruler} · ${ast.arcana} |`);
    L.push(`| **Decan & Cusp Status** | ${ast.decan} · ${ast.cuspNote} |`);
    L.push(`| **Birth Time Solar Vector** | ${ast.solarVector} |`);
    L.push(`| **Natal Lunar Phase** | ${ast.lunarPhase} (${ast.lunarIllumination} illumination) |`);
    L.push(`| **Chinese Zodiac** | ${ast.chineseZodiac} |`);
    L.push(`| **Geodetic / Location Node** | ${ast.locationNote} |`);
    L.push(``);

    // 2. Numerology & Gematria
    L.push(`## 2. Multi-System Gematria & Pythagorean Numerology`);
    L.push(``);
    L.push(`### A. Gematria Signatures (\`${gn.cleanName}\`)`);
    L.push(`| System | Raw Value | Reduced |`);
    L.push(`| :--- | ---: | ---: |`);
    L.push(`| **English Ordinal (A=1..Z=26)** | ${gn.gematria.ordinal} | ${gn.gematria.ordinalReduced} |`);
    L.push(`| **Reverse Ordinal (Z=1..A=26)** | ${gn.gematria.reverse} | — |`);
    L.push(`| **Pythagorean Full Reduction** | ${gn.gematria.pythagorean} | ${gn.numerology.expression} |`);
    L.push(`| **English Sumerian (Ordinal x 6)** | ${gn.gematria.sumerian} | — |`);
    L.push(`| **Chaldean Vibration (1..8)** | ${gn.gematria.chaldean} | ${gn.gematria.chaldeanReduced} |`);
    L.push(`| **Agrippa / Standard Hebrew-Equiv.** | ${gn.gematria.agrippa} | — |`);
    L.push(``);

    L.push(`### B. Pythagorean Numerology`);
    L.push(`- **Life Path Number:** **${gn.numerology.lifePath}** — ${gn.numerology.lifePathMeaning}`);
    L.push(`- **Expression / Destiny Number:** **${gn.numerology.expression}** — ${gn.numerology.expressionMeaning}`);
    L.push(`- **Soul Urge (Vowels):** **${gn.numerology.soulUrge}** · **Personality (Consonants):** **${gn.numerology.personality}** · **Birthday:** **${gn.numerology.birthdayNum}** · **Maturity:** **${gn.numerology.maturity}**`);
    L.push(`- **Personal Harmonic Resonance:** **${gn.numerology.harmonicHz} Hz**`);
    L.push(``);

    // 3. Pyramid Initiation & Acrostic Pass
    L.push(`## 3. Pyramid Initiation & 8-Letter Acrostic Pass`);
    L.push(``);
    L.push(`- **Acrostic Pass Key:** \`${gn.pyramidPass.acrostic.split("").join("-")}\``);
    L.push(`- **Numeric Sequence:** \`${gn.pyramidPass.sequence.map(s => s.val).join("-")}\``);
    L.push(`- **Acrostic Sum:** **${gn.pyramidPass.sum}** (${gn.pyramidPass.sumIsPrime ? "Prime Number" : "Composite"} · Reduced: **${gn.pyramidPass.sumReduced}**)`);
    L.push(`- **Three Convalescent Creation Keys:**`);
    L.push(`  1. **Queen's Chamber (Frequency Healing):** ${gn.numerology.harmonicHz} Hz harmonic field alignment & receptive integration.`);
    L.push(`  2. **King's Chamber (Geometric Restructuring):** Tetrahedral resonance (14:11 / 51.84 deg Giza slope · pi & phi lock).`);
    L.push(`  3. **Subterranean Chamber (Temporal & Shadow Integration):** *Solve et Coagula* — transmutation of recursive timelines.`);
    L.push(``);

    // 4. DA-13 Symbolic Overlay (Columns A -> M)
    L.push(`## 4. DA-13 Symbolic Overlay Table (Chain A · L1–L13)`);
    L.push(``);
    L.push(`| Layer | Major Arcana (sum%22) | Hebrew | Gem6 | Element | Rosic. Color | Keyword | Num | Parity | Ent | Prod%1000 | First6..Last6 |`);
    L.push(`| :--- | :--- | :--- | :--- | :--- | :--- | :--- | ---: | ---: | ---: | ---: | :--- |`);
    for (const row of layersA) {
      L.push(`| **${row.label}** | ${row.tarot.roman} — ${row.tarot.name} | ${row.tarot.hebrew} | \`${row.gematria6}\` | ${row.element} | ${row.color} | ${row.keyword} | ${row.numerology} | ${row.parity} | ${row.entropy.toFixed(3)} | ${row.prodMod1000} | \`${row.first6}..${row.last6}\` |`);
    }
    L.push(``);
    L.push(`### Pattern Synthesis`);
    L.push(`- **Dominant Element:** **${synthesis.dominantElement}** (Fire: ${synthesis.elemCounts.Fire}, Water: ${synthesis.elemCounts.Water}, Air: ${synthesis.elemCounts.Air}, Earth: ${synthesis.elemCounts.Earth})`);
    if (synthesis.repeatedTarot.length > 0) {
      L.push(`- **Repeated Major Arcana Motifs:** ${synthesis.repeatedTarot.map(([k, v]) => `${k} (x${v})`).join(", ")}`);
    } else {
      L.push(`- **Repeated Major Arcana Motifs:** None (all 13 layers occupy distinct Arcana)`);
    }
    L.push(`- **Key Anchor Nodes:**`);
    L.push(`  - \`L1\` (Identity Anchor): **${synthesis.l1Anchor.tarot.roman} ${synthesis.l1Anchor.tarot.name}** — ${synthesis.l1Anchor.tarot.meaning}`);
    L.push(`  - \`L3\` (Initiation Vector): **${synthesis.l3Initiation.tarot.roman} ${synthesis.l3Initiation.tarot.name}** — ${synthesis.l3Initiation.tarot.meaning}`);
    L.push(`  - \`L10\` (Alchemical Pivot): **${synthesis.l10Transmutation.tarot.roman} ${synthesis.l10Transmutation.tarot.name}** — ${synthesis.l10Transmutation.tarot.meaning}`);
    L.push(`  - \`L13\` (Terminal Seal): **${synthesis.l13TerminalSeal.tarot.roman} ${synthesis.l13TerminalSeal.tarot.name}** — ${synthesis.l13TerminalSeal.tarot.meaning}`);
    L.push(``);

    // 5. 633-Page Secret Teachings Verbatim Corpus Projection
    L.push(`## 5. Deterministic 633-Page Corpus Projection (*The Secret Teachings of All Ages*)`);
    L.push(``);
    L.push(`Projection Law: \`pdf_page = (int(L_i, 16) % 633) + 1\`, \`char_offset = (int(L_i, 16) // 633) % len(page_text)\`, 1928 Folio Law \`F(c) = 17 + 4c\`.`);
    L.push(``);
    for (const row of layersA) {
      const p = row.pdfProjection;
      L.push(`### ${row.label} · ${row.tarot.roman} ${row.tarot.name} -> PDF p.${p.pdfPage} (1928 Folio ~p.${p.folioPage} · Ch. ${p.hallChapter.num}: *${p.hallChapter.title}*)`);
      L.push(`- **Hash:** \`${row.hash}\``);
      L.push(`- **Character Offset:** \`${p.charOffset}\``);
      L.push(`- **Verbatim Excerpt:**`);
      L.push(`  > "...${p.excerpt}..."`);
      L.push(``);
    }

    // 6. 5-Corpus Hermetic Alignment
    L.push(`## 6. Five-Corpus Hermetic Alignment (\`(int(L_i, 16) % N) + 1\`)`);
    L.push(``);
    L.push(`| Layer | Corpus Hermeticum (17) | Chymical Wedding (7) | Sepher Yetzirah (32) | Mutus Liber (15) | Hall Chapter (45) |`);
    L.push(`| :--- | :--- | :--- | :--- | :--- | :--- |`);
    for (const row of layersA) {
      const c = row.corpora;
      L.push(`| **${row.label}** | #${c.corpusHermeticum.idx}: ${c.corpusHermeticum.text.split("—")[0].trim()} | Day ${c.chymicalWedding.idx} | Path ${c.sepherYetzirah.idx} | Plate ${c.mutusLiber.idx} | Ch. ${c.hallChapterMod.idx} |`);
    }
    L.push(``);
    const l13c = layersA[12].corpora;
    L.push(`### L13 Terminal Seal Full Five-Corpus Convergence`);
    L.push(`1. **Corpus Hermeticum:** ${l13c.corpusHermeticum.text}`);
    L.push(`2. **Chymical Wedding:** ${l13c.chymicalWedding.text}`);
    L.push(`3. **Sepher Yetzirah:** ${l13c.sepherYetzirah.text}`);
    L.push(`4. **Mutus Liber:** ${l13c.mutusLiber.text}`);
    L.push(`5. **Manly P. Hall:** ${l13c.hallChapterMod.text}`);
    L.push(``);

    // 7. DA-13 3-Gate Quantum Middleware
    L.push(`## 7. DA-13 3-Gate Quantum Middleware Analysis`);
    L.push(``);
    for (const g of gates) {
      L.push(`### ${g.gate} — ${g.subtitle}`);
      L.push(`- **SHA-256:** \`${g.hash}\``);
      L.push(`- **Confidence:** ${g.confidence}% · **Summary:** ${g.summary}`);
      const d = g.analysis.distribution;
      L.push(`- **Byte-Band Distribution:** Foundation \`${d.foundation}\` | Expansion \`${d.expansion}\` | Mastery \`${d.mastery}\` | Transcendence \`${d.transcendence}\``);
      if (g.analysis.namedHits.length > 0) {
        L.push(`- **Dictionary Signatures:** ${g.analysis.namedHits.slice(0, 8).map(h => `\`${h.pair}\` (${h.meaning})`).join("; ")}`);
      }
      L.push(``);
    }

    // 8. Engine 3: Hybrid Book-Cipher + DA-13^2
    L.push(`## 8. Engine 3: Hybrid Book-Cipher + DA-13^2 (169-Subfold) Synthesis`);
    L.push(``);
    L.push(`- **Constants:** \`M = 1,000,000,007\`, \`P = 15,485,863\`, \`Knuth = 2,654,435,761\``);
    L.push(`- **Initial Digest D0:** \`${hybridCipher.D0}\` (${hybridCipher.blockCount} nine-digit blocks)`);
    L.push(`- **Extracted 13-Word Sequence from 633-Page PDF:**`);
    L.push(`  \`${hybridCipher.extractedWords.map(w => w.word).join(" · ")}\``);
    L.push(`- **FINAL_PASS (128-char Base36+SymCode):**`);
    L.push(`  \`${hybridCipher.finalPass}\``);
    L.push(`- **H_PASS (\`SHA-256(FINAL_PASS)\`):**`);
    L.push(`  \`${hybridCipher.hPass}\``);
    L.push(``);

    // 9. Complete Chain A & Chain B Digest Ledger
    L.push(`## 9. Complete Dual-Chain SHA-256 Digest Ledger`);
    L.push(``);
    L.push(`| Layer | Chain A (UTF-8 En-Dash · Hex-Chained) | Chain B (ASCII Hyphen · Raw 32-Byte Chained) |`);
    L.push(`| :--- | :--- | :--- |`);
    for (let i = 0; i < 13; i++) {
      L.push(`| **L${i + 1}** | \`${layersA[i].hash}\` | \`${layersB[i].hash}\` |`);
    }
    L.push(``);
    L.push(`---`);
    L.push(`*Epistemic Note: All SHA-256 digests, modular indices, Gematria sums, astronomical approximations, and 633-page Secret Teachings excerpts above are deterministically computed from the input string and verified PDF text. Symbolic, Tarot, and Hermetic correspondences are interpretive frameworks layered on top of those deterministic coordinates.*`);

    return L.join("\n");
  }

  function downloadBlob(blob, filename) {
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = filename;
    document.body.appendChild(a);
    a.click();
    setTimeout(() => {
      document.body.removeChild(a);
      URL.revokeObjectURL(url);
    }, 300);
  }

  function downloadMarkdown(result) {
    const md = generateMarkdown(result);
    const fname = `${slugify(result.input.name)}_da13_universal_analysis.md`;
    downloadBlob(new Blob([md], { type: "text/markdown;charset=utf-8" }), fname);
  }

  // =========================================================================
  // PURE-JS MULTI-PAGE PDF 1.4 BINARY GENERATOR (Courier Monospace Dossier)
  // =========================================================================

  function sanitizeAscii(str) {
    return (str || "")
      .replace(/[\u2013\u2014]/g, "-")
      .replace(/[\u2018\u2019]/g, "'")
      .replace(/[\u201C\u201D]/g, '"')
      .replace(/\u2026/g, "...")
      .replace(/\u00B7/g, " | ")
      .replace(/\u2192/g, "->")
      .replace(/\u00B0/g, " deg")
      .replace(/[^\x20-\x7E]/g, "");
  }

  function escapePdfText(str) {
    return sanitizeAscii(str)
      .replace(/\\/g, "\\\\")
      .replace(/\(/g, "\\(")
      .replace(/\)/g, "\\)");
  }

  function wrapLine(text, maxChars) {
    const clean = sanitizeAscii(text);
    if (clean.length <= maxChars) return [clean];
    const words = clean.split(" ");
    const out = [];
    let cur = "";
    for (const w of words) {
      if (w.length > maxChars) {
        if (cur) { out.push(cur); cur = ""; }
        for (let i = 0; i < w.length; i += maxChars) {
          out.push(w.slice(i, i + maxChars));
        }
        continue;
      }
      if (!cur) cur = w;
      else if (cur.length + 1 + w.length <= maxChars) cur += " " + w;
      else { out.push(cur); cur = w; }
    }
    if (cur) out.push(cur);
    return out.length ? out : [""];
  }

  function buildPdfLines(result) {
    const md = generateMarkdown(result);
    const rawLines = md.split("\n");
    const styled = [];

    for (const raw of rawLines) {
      const trimmed = raw.trim();
      if (trimmed.startsWith("# ")) {
        styled.push({ kind: "h1", text: trimmed.slice(2).toUpperCase() });
      } else if (trimmed.startsWith("## ")) {
        styled.push({ kind: "spacer", text: "" });
        styled.push({ kind: "h2", text: trimmed.slice(3).toUpperCase() });
      } else if (trimmed.startsWith("### ")) {
        styled.push({ kind: "h3", text: trimmed.slice(4) });
      } else if (trimmed === "---") {
        styled.push({ kind: "rule", text: "-".repeat(86) });
      } else if (trimmed.startsWith("| :---") || trimmed.startsWith("|---")) {
        continue;
      } else {
        const plain = raw
          .replace(/\*\*/g, "")
          .replace(/`/g, "")
          .replace(/^>\s*/, "  | ");
        const wrapped = wrapLine(plain, 86);
        for (const w of wrapped) styled.push({ kind: "body", text: w });
      }
    }
    return styled;
  }

  function generatePdfBytes(result) {
    const lines = buildPdfLines(result);
    const pageW = 612; // Letter width (pt)
    const pageH = 792; // Letter height (pt)
    const marginX = 42;
    const topY = 748;
    const bottomY = 48;

    // Paginate
    const pages = [];
    let curPage = [];
    let y = topY;

    const lineHeight = (kind) => kind === "h1" ? 18 : kind === "h2" ? 15 : kind === "h3" ? 13 : kind === "spacer" ? 6 : 11.2;

    for (const item of lines) {
      const lh = lineHeight(item.kind);
      if (y - lh < bottomY) {
        pages.push(curPage);
        curPage = [];
        y = topY;
      }
      curPage.push({ ...item, y });
      y -= lh;
    }
    if (curPage.length > 0) pages.push(curPage);

    // Build PDF 1.4 objects
    // Obj 1: Catalog, Obj 2: Pages, Obj 3: Font Courier, Obj 4: Font Courier-Bold
    const objects = [];
    const pageObjIds = [];

    objects.push("1 0 obj\n<< /Type /Catalog /Pages 2 0 R >>\nendobj\n");
    objects.push(""); // placeholder for Obj 2 (Pages)
    objects.push("3 0 obj\n<< /Type /Font /Subtype /Type1 /BaseFont /Courier >>\nendobj\n");
    objects.push("4 0 obj\n<< /Type /Font /Subtype /Type1 /BaseFont /Courier-Bold >>\nendobj\n");

    let nextObjId = 5;
    const totalPages = pages.length;

    pages.forEach((pLines, pIdx) => {
      const contentObjId = nextObjId++;
      const pageObjId = nextObjId++;
      pageObjIds.push(pageObjId);

      const cmds = [];
      // Dark emerald header banner on each page
      cmds.push("0.02 0.14 0.07 rg");
      cmds.push(`0 ${pageH - 28} ${pageW} 28 re f`);
      cmds.push("0.20 0.95 0.45 rg");
      cmds.push(`BT /F2 8.5 Tf ${marginX} ${pageH - 18} Td (DA-13 UNIVERSAL ENCODER // ESOTERIC HASH DOSSIER // ${escapePdfText(result.input.name.toUpperCase())}) Tj ET`);
      cmds.push(`BT /F1 8 Tf ${pageW - 105} ${pageH - 18} Td (PAGE ${pIdx + 1} OF ${totalPages}) Tj ET`);

      // Body text
      for (const item of pLines) {
        if (item.kind === "spacer" || !item.text) continue;
        if (item.kind === "h1") {
          cmds.push("0.02 0.25 0.10 rg");
          cmds.push(`BT /F2 13 Tf ${marginX} ${item.y.toFixed(1)} Td (${escapePdfText(item.text)}) Tj ET`);
        } else if (item.kind === "h2") {
          cmds.push("0.03 0.35 0.14 rg");
          cmds.push(`BT /F2 10.5 Tf ${marginX} ${item.y.toFixed(1)} Td (${escapePdfText(item.text)}) Tj ET`);
        } else if (item.kind === "h3") {
          cmds.push("0.05 0.28 0.12 rg");
          cmds.push(`BT /F2 9 Tf ${marginX} ${item.y.toFixed(1)} Td (${escapePdfText(item.text)}) Tj ET`);
        } else if (item.kind === "rule") {
          cmds.push("0.55 0.72 0.60 rg");
          cmds.push(`BT /F1 8 Tf ${marginX} ${item.y.toFixed(1)} Td (${escapePdfText(item.text)}) Tj ET`);
        } else {
          cmds.push("0.08 0.12 0.09 rg");
          cmds.push(`BT /F1 8.2 Tf ${marginX} ${item.y.toFixed(1)} Td (${escapePdfText(item.text)}) Tj ET`);
        }
      }

      // Footer
      cmds.push("0.40 0.50 0.44 rg");
      cmds.push(`BT /F1 7.5 Tf ${marginX} 24 Td (GENERATED ${escapePdfText(result.generatedAt)} | DETERMINISTIC SHA-256 + 633-PAGE SECRET TEACHINGS CORPUS) Tj ET`);

      const streamStr = cmds.join("\n") + "\n";
      objects.push(`${contentObjId} 0 obj\n<< /Length ${streamStr.length} >>\nstream\n${streamStr}endstream\nendobj\n`);
      objects.push(`${pageObjId} 0 obj\n<< /Type /Page /Parent 2 0 R /MediaBox [0 0 ${pageW} ${pageH}] /Resources << /Font << /F1 3 0 R /F2 4 0 R >> >> /Contents ${contentObjId} 0 R >>\nendobj\n`);
    });

    objects[1] = `2 0 obj\n<< /Type /Pages /Kids [${pageObjIds.map(id => `${id} 0 R`).join(" ")}] /Count ${pageObjIds.length} >>\nendobj\n`;

    // Assemble PDF with xref table
    let pdf = "%PDF-1.4\n";
    const offsets = [0];
    for (const obj of objects) {
      offsets.push(pdf.length);
      pdf += obj;
    }
    const xrefPos = pdf.length;
    pdf += `xref\n0 ${objects.length + 1}\n`;
    pdf += "0000000000 65535 f \n";
    for (let i = 1; i < offsets.length; i++) {
      pdf += String(offsets[i]).padStart(10, "0") + " 00000 n \n";
    }
    pdf += `trailer\n<< /Size ${objects.length + 1} /Root 1 0 R >>\nstartxref\n${xrefPos}\n%%EOF`;

    const bytes = new Uint8Array(pdf.length);
    for (let i = 0; i < pdf.length; i++) bytes[i] = pdf.charCodeAt(i) & 0xFF;
    return bytes;
  }

  function downloadPDF(result) {
    const bytes = generatePdfBytes(result);
    const fname = `${slugify(result.input.name)}_da13_universal_analysis.pdf`;
    downloadBlob(new Blob([bytes], { type: "application/pdf" }), fname);
  }

  global.DA13Exporter = {
    generateMarkdown,
    downloadMarkdown,
    downloadPDF
  };
})(window);
