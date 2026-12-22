/*
 * Copyright 2024-2026 Nicole Bess
 * SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
 *
 * Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
 * OR a separately executed formal Commercial License Contract with Nicole Bess.
 * See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.
 */

/**
 * DA-13 Universal Encoder Dashboard Controller
 */
(function () {
  "use strict";

  const geo = new window.SacredGeometryCanvas("geo-canvas");
  let currentResult = null;

  // DOM refs
  const corpusStatus = document.getElementById("corpus-status");
  const toggleCrtBtn = document.getElementById("toggle-crt");
  const form = document.getElementById("encoder-form");
  const btnRun = document.getElementById("btn-run");
  const btnClear = document.getElementById("btn-clear");
  const btnPreset = document.getElementById("btn-preset-nicole");

  const livePanel = document.getElementById("live-panel");
  const stageBadge = document.getElementById("stage-badge");
  const consoleLog = document.getElementById("console-log");
  const cascadeStrip = document.getElementById("cascade-strip");

  const exportBar = document.getElementById("export-bar");
  const exportMeta = document.getElementById("export-meta");
  const resultsPanel = document.getElementById("results-panel");

  const btnDlMd = document.getElementById("btn-dl-md");
  const btnDlPdf = document.getElementById("btn-dl-pdf");
  const btnCopyMd = document.getElementById("btn-copy-md");

  // Check corpus load status
  if (window.SECRET_TEACHINGS_CORPUS && window.SECRET_TEACHINGS_CORPUS.totalPages) {
    const c = window.SECRET_TEACHINGS_CORPUS;
    corpusStatus.textContent = `CORPUS LOCKED: ${c.totalPages} PAGES · SHA ${c.sha256.slice(0, 8)}…`;
    corpusStatus.classList.add("ok");
  } else {
    corpusStatus.textContent = "CORPUS: OFFLINE";
  }

  // CRT toggle
  toggleCrtBtn.addEventListener("click", () => {
    const on = document.body.classList.toggle("crt-on");
    toggleCrtBtn.textContent = on ? "CRT: ON" : "CRT: OFF";
  });

  // Preset loader (reproduces Nicole Bess archive cascade bit-for-bit)
  btnPreset.addEventListener("click", () => {
    document.getElementById("inp-name").value = "Nicole Bess";
    document.getElementById("inp-date").value = "1996-03-06";
    document.getElementById("inp-time").value = "17:46";
    document.getElementById("inp-location").value = "Phoenix, AZ";
    document.getElementById("inp-intent").value = "Pyramid Initiation & Nicolbos Pass";
  });

  btnClear.addEventListener("click", () => {
    form.reset();
    livePanel.classList.add("hidden");
    exportBar.classList.add("hidden");
    resultsPanel.classList.add("hidden");
    consoleLog.innerHTML = "";
    cascadeStrip.innerHTML = "";
    currentResult = null;
  });

  // Tab switching
  document.querySelectorAll(".tab-btn").forEach(btn => {
    btn.addEventListener("click", () => {
      document.querySelectorAll(".tab-btn").forEach(b => b.classList.remove("active"));
      document.querySelectorAll(".tab-pane").forEach(p => p.classList.remove("active"));
      btn.classList.add("active");
      document.getElementById(btn.dataset.tab).classList.add("active");
    });
  });

  function esc(str) {
    return String(str ?? "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function appendLog(text, accent = false) {
    const now = new Date().toISOString().slice(11, 23);
    const div = document.createElement("div");
    div.className = "log-line" + (accent ? " accent" : "");
    div.innerHTML = `<span class="ts">[${now}]</span>${esc(text)}`;
    consoleLog.appendChild(div);
    consoleLog.scrollTop = consoleLog.scrollHeight;
  }

  // Form submit -> run live cascade
  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    const input = {
      name: document.getElementById("inp-name").value,
      birthDate: document.getElementById("inp-date").value,
      birthTime: document.getElementById("inp-time").value,
      location: document.getElementById("inp-location").value,
      intent: document.getElementById("inp-intent").value
    };

    btnRun.disabled = true;
    livePanel.classList.remove("hidden");
    exportBar.classList.add("hidden");
    resultsPanel.classList.add("hidden");
    consoleLog.innerHTML = "";
    cascadeStrip.innerHTML = "";

    geo.setActive(true);
    appendLog(`INITIATING DA-13 UNIVERSAL ENCODER FOR SUBJECT: ${input.name.toUpperCase()}`, true);

    try {
      const result = await window.DA13Engine.runFullAnalysis(input, (stage, detail) => {
        stageBadge.textContent = stage.split("//")[0].trim();
        geo.triggerPulse();

        if (detail && detail.canonicalSeedA) {
          appendLog(`${stage}`, true);
          appendLog(`  CHAIN_A_SEED : ${detail.canonicalSeedA}`);
          appendLog(`  CHAIN_B_SEED : ${detail.canonicalSeedB}`);
          appendLog(`  PIPE_SEED    : ${detail.pipeSeed}`);
        } else if (detail && detail.layer) {
          const l = detail.layer;
          appendLog(`  ${l.label} :: ${l.hash.slice(0, 16)}…${l.hash.slice(-8)} | ARCANA: ${l.tarot.roman} ${l.tarot.name} | ${l.element}/${l.color} | PDF p.${l.pdfProjection.pdfPage} (f.${l.pdfProjection.folioPage})`);
          const chip = document.createElement("div");
          chip.className = "layer-chip locked";
          chip.innerHTML = `
            <div class="lc-head"><span>${l.label} · ${esc(l.tarot.roman)} ${esc(l.tarot.name)}</span><span>${esc(l.gematria6)}</span></div>
            <div class="lc-hash">${esc(l.first6)}…${esc(l.last6)}</div>
            <div class="lc-meta">${esc(l.element)} · ${esc(l.color)} · p.${l.pdfProjection.pdfPage}</div>
          `;
          cascadeStrip.appendChild(chip);
        } else {
          appendLog(stage, true);
        }
      });

      currentResult = result;
      renderAllTabs(result);
      exportMeta.textContent = `${result.input.name} · L1: ${result.layersA[0].first6}… -> L13: ${result.layersA[12].first6}… · H_PASS: ${result.hybridCipher.hPass.slice(0, 16)}…`;
      exportBar.classList.remove("hidden");
      resultsPanel.classList.remove("hidden");
      stageBadge.textContent = "COMPLETE";
    } catch (err) {
      appendLog(`ERROR: ${err.message}`, true);
      stageBadge.textContent = "ERROR";
    } finally {
      geo.setActive(false);
      btnRun.disabled = false;
    }
  });

  // Export handlers
  btnDlMd.addEventListener("click", () => {
    if (currentResult) window.DA13Exporter.downloadMarkdown(currentResult);
  });

  btnDlPdf.addEventListener("click", () => {
    if (currentResult) window.DA13Exporter.downloadPDF(currentResult);
  });

  btnCopyMd.addEventListener("click", async () => {
    if (!currentResult) return;
    const md = window.DA13Exporter.generateMarkdown(currentResult);
    try {
      await navigator.clipboard.writeText(md);
      btnCopyMd.textContent = "[ COPIED! ]";
      setTimeout(() => { btnCopyMd.textContent = "[ COPY MARKDOWN ]"; }, 1600);
    } catch {
      btnCopyMd.textContent = "[ USE DOWNLOAD ]";
    }
  });

  // =========================================================================
  // RENDER TABS
  // =========================================================================

  function renderAllTabs(res) {
    renderOverviewTab(res);
    renderOverlayTab(res);
    renderCorpusTab(res);
    renderGatesTab(res);
    renderMarkdownTab(res);
  }

  function renderOverviewTab(res) {
    const { gematriaAndNumerology: gn, astrology: ast, synthesis } = res;
    const el = document.getElementById("tab-overview");

    el.innerHTML = `
      <div class="cards-grid">
        <div class="card">
          <h3>☉ Astrological &amp; Geodetic Profile</h3>
          <div class="kv-row"><span class="k">Sun Sign</span><span class="v">${esc(ast.sunSign)} (${esc(ast.degreeApprox)})</span></div>
          <div class="kv-row"><span class="k">Element / Modality</span><span class="v">${esc(ast.element)} · ${esc(ast.modality)}</span></div>
          <div class="kv-row"><span class="k">Planetary Ruler</span><span class="v">${esc(ast.ruler)}</span></div>
          <div class="kv-row"><span class="k">Tarot Attribution</span><span class="v">${esc(ast.arcana)}</span></div>
          <div class="kv-row"><span class="k">Decan &amp; Cusp</span><span class="v">${esc(ast.decan)} · ${esc(ast.cuspNote)}</span></div>
          <div class="kv-row"><span class="k">Solar Vector</span><span class="v">${esc(ast.solarVector)}</span></div>
          <div class="kv-row"><span class="k">Natal Lunar Phase</span><span class="v">${esc(ast.lunarPhase)} (${esc(ast.lunarIllumination)})</span></div>
          <div class="kv-row"><span class="k">Chinese Zodiac</span><span class="v">${esc(ast.chineseZodiac)}</span></div>
          <div class="kv-row"><span class="k">Geodetic Node</span><span class="v">${esc(ast.locationNote)}</span></div>
        </div>

        <div class="card">
          <h3>⟁ Multi-System Gematria (${esc(gn.cleanName)})</h3>
          <div class="kv-row"><span class="k">English Ordinal (A=1..Z=26)</span><span class="v">${gn.gematria.ordinal} (red. ${gn.gematria.ordinalReduced})</span></div>
          <div class="kv-row"><span class="k">Reverse Ordinal (Z=1..A=26)</span><span class="v">${gn.gematria.reverse}</span></div>
          <div class="kv-row"><span class="k">Pythagorean Full Reduction</span><span class="v">${gn.gematria.pythagorean} (Expr. ${gn.numerology.expression})</span></div>
          <div class="kv-row"><span class="k">English Sumerian (Ord × 6)</span><span class="v">${gn.gematria.sumerian}</span></div>
          <div class="kv-row"><span class="k">Chaldean Vibration (1..8)</span><span class="v">${gn.gematria.chaldean} (red. ${gn.gematria.chaldeanReduced})</span></div>
          <div class="kv-row"><span class="k">Agrippa / Hebrew-Equiv.</span><span class="v">${gn.gematria.agrippa}</span></div>
          <div class="kv-row"><span class="k">Personal Harmonic</span><span class="v">${gn.numerology.harmonicHz} Hz</span></div>
        </div>

        <div class="card">
          <h3>Δ Pythagorean Numerology</h3>
          <div class="kv-row"><span class="k">Life Path Number</span><span class="v"><strong>${gn.numerology.lifePath}</strong></span></div>
          <div style="font-size:11.5px;color:var(--green-soft);margin:6px 0 10px;">${esc(gn.numerology.lifePathMeaning)}</div>
          <div class="kv-row"><span class="k">Expression / Destiny</span><span class="v">${gn.numerology.expression}</span></div>
          <div class="kv-row"><span class="k">Soul Urge (Vowels)</span><span class="v">${gn.numerology.soulUrge}</span></div>
          <div class="kv-row"><span class="k">Personality (Consonants)</span><span class="v">${gn.numerology.personality}</span></div>
          <div class="kv-row"><span class="k">Birthday / Maturity</span><span class="v">${gn.numerology.birthdayNum} / ${gn.numerology.maturity}</span></div>
        </div>

        <div class="card">
          <h3>▲ Pyramid Initiation &amp; Acrostic Pass</h3>
          <div class="kv-row"><span class="k">8-Letter Acrostic Key</span><span class="v"><strong>${esc(gn.pyramidPass.acrostic.split("").join("-"))}</strong></span></div>
          <div class="kv-row"><span class="k">Numeric Sequence</span><span class="v">${esc(gn.pyramidPass.sequence.map(s => s.val).join("-"))}</span></div>
          <div class="kv-row"><span class="k">Acrostic Sum</span><span class="v">${gn.pyramidPass.sum} (${gn.pyramidPass.sumIsPrime ? "PRIME" : "COMPOSITE"} · red. ${gn.pyramidPass.sumReduced})</span></div>
          <div class="kv-row"><span class="k">Dominant Cascade Element</span><span class="v">${esc(synthesis.dominantElement)} (F:${synthesis.elemCounts.Fire} W:${synthesis.elemCounts.Water} A:${synthesis.elemCounts.Air} E:${synthesis.elemCounts.Earth})</span></div>
          <div class="kv-row"><span class="k">Repeated Arcana Motifs</span><span class="v">${synthesis.repeatedTarot.length ? esc(synthesis.repeatedTarot.map(([k, v]) => `${k} ×${v}`).join(", ")) : "All 13 Distinct"}</span></div>
          <div class="kv-row"><span class="k">L1 Anchor -> L13 Seal</span><span class="v">${esc(synthesis.l1Anchor.tarot.name)} → ${esc(synthesis.l13TerminalSeal.tarot.name)}</span></div>
        </div>
      </div>
    `;
  }

  function renderOverlayTab(res) {
    const el = document.getElementById("tab-overlay");
    const rowsHtml = res.layersA.map(r => `
      <tr>
        <td><strong>${r.label}</strong></td>
        <td>${esc(r.tarot.roman)} — ${esc(r.tarot.name)}<br/><span style="color:var(--green-muted);font-size:10px;">${esc(r.tarot.hebrew)} · ${esc(r.tarot.astro)}</span></td>
        <td class="mono-code">${esc(r.gematria6)}</td>
        <td>${esc(r.element)}</td>
        <td>${esc(r.color)}</td>
        <td>${esc(r.keyword)}</td>
        <td>${r.numerology}</td>
        <td>${r.parity}</td>
        <td>${r.entropy.toFixed(3)}</td>
        <td>${r.prodMod1000}</td>
        <td class="mono-code">${esc(r.first6)}..${esc(r.last6)}</td>
      </tr>
    `).join("");

    const ledgerHtml = res.layersA.map((a, i) => `
      <tr>
        <td><strong>L${i + 1}</strong></td>
        <td class="mono-code">${esc(a.hash)}</td>
        <td class="mono-code">${esc(res.layersB[i].hash)}</td>
      </tr>
    `).join("");

    el.innerHTML = `
      <div class="panel-title" style="margin-bottom:8px;">DA-13 SYMBOLIC OVERLAY (COLUMNS A → M · CHAIN A)</div>
      <div class="table-wrap">
        <table>
          <thead>
            <tr>
              <th>Layer</th><th>Major Arcana (sum%22)</th><th>Gem6</th><th>Element</th><th>Rosic. Color</th>
              <th>Keyword</th><th>Num</th><th>Parity</th><th>Ent</th><th>Prod%1000</th><th>First6..Last6</th>
            </tr>
          </thead>
          <tbody>${rowsHtml}</tbody>
        </table>
      </div>

      <div class="panel-title" style="margin-bottom:8px;">DUAL-CHAIN SHA-256 DIGEST LEDGER (HEX-CHAINED VS RAW 32-BYTE CHAINED)</div>
      <div class="table-wrap">
        <table>
          <thead>
            <tr><th>Layer</th><th>Chain A (UTF-8 En-Dash · Hex-Chained)</th><th>Chain B (ASCII Hyphen · Raw-Byte Chained)</th></tr>
          </thead>
          <tbody>${ledgerHtml}</tbody>
        </table>
      </div>
    `;
  }

  function renderCorpusTab(res) {
    const el = document.getElementById("tab-corpus");

    const fiveCorpRows = res.layersA.map(r => {
      const c = r.corpora;
      return `
        <tr>
          <td><strong>${r.label}</strong></td>
          <td>#${c.corpusHermeticum.idx}: ${esc(c.corpusHermeticum.text)}</td>
          <td>${esc(c.chymicalWedding.text)}</td>
          <td>${esc(c.sepherYetzirah.text)}</td>
          <td>${esc(c.mutusLiber.text)}</td>
          <td>${esc(c.hallChapterMod.text)}</td>
        </tr>
      `;
    }).join("");

    const verbatimCards = res.layersA.map(r => {
      const p = r.pdfProjection;
      return `
        <div class="excerpt-card">
          <div class="excerpt-head">
            <span>${r.label} · ${esc(r.tarot.roman)} ${esc(r.tarot.name)} (${esc(r.element)} / ${esc(r.color)})</span>
            <span>PDF p.${p.pdfPage} · 1928 Folio ~p.${p.folioPage} · Ch. ${p.hallChapter.num}: ${esc(p.hallChapter.title)}</span>
          </div>
          <div style="font-size:10.5px;color:var(--green-muted);margin-bottom:6px;">SHA-256: ${esc(r.hash)} · Offset: ${p.charOffset}</div>
          <div class="excerpt-quote">"...${esc(p.excerpt)}..."</div>
        </div>
      `;
    }).join("");

    el.innerHTML = `
      <div class="card" style="margin-bottom:16px;">
        <h3>⌕ Live 633-Page Corpus Search (Manly P. Hall — The Secret Teachings of All Ages)</h3>
        <div class="search-row">
          <input id="corpus-search-inp" type="text" placeholder="Search any term across all 633 pages (e.g. sphinx, pyramid, sephiroth, chemical marriage, 33)..." />
          <button id="corpus-search-btn" class="btn" type="button" style="padding:8px 14px;">SEARCH</button>
        </div>
        <div id="corpus-search-results"></div>
      </div>

      <div class="panel-title" style="margin-bottom:8px;">DETERMINISTIC 633-PAGE VERBATIM PROJECTION (L1–L13)</div>
      ${verbatimCards}

      <div class="panel-title" style="margin:18px 0 8px;">FIVE-CORPUS HERMETIC ALIGNMENT ((INT(L_i, 16) % N) + 1)</div>
      <div class="table-wrap">
        <table>
          <thead>
            <tr>
              <th>Layer</th><th>Corpus Hermeticum (17)</th><th>Chymical Wedding (7)</th>
              <th>Sepher Yetzirah (32)</th><th>Mutus Liber (15)</th><th>Manly P. Hall (45)</th>
            </tr>
          </thead>
          <tbody>${fiveCorpRows}</tbody>
        </table>
      </div>
    `;

    // Wire up live search
    const searchInp = document.getElementById("corpus-search-inp");
    const searchBtn = document.getElementById("corpus-search-btn");
    const searchOut = document.getElementById("corpus-search-results");

    const doSearch = () => {
      const q = searchInp.value.trim();
      if (q.length < 2) {
        searchOut.innerHTML = `<div style="color:var(--green-muted);font-size:11.5px;">Enter at least 2 characters to search the 633-page PDF.</div>`;
        return;
      }
      const hits = window.DA13Engine.searchCorpus(q, 20);
      if (!hits.length) {
        searchOut.innerHTML = `<div style="color:var(--green-muted);font-size:11.5px;">No verbatim hits for "${esc(q)}".</div>`;
        return;
      }
      searchOut.innerHTML = `<div style="color:var(--green);font-size:11px;margin-bottom:8px;">Found ${hits.length}${hits.length === 20 ? "+" : ""} matching pages:</div>` +
        hits.map(h => `
          <div class="excerpt-card" style="padding:9px 11px;">
            <div class="excerpt-head" style="font-size:11px;">
              <span>PDF p.${h.pdfPage} (1928 Folio ~p.${h.folioPage})</span>
              <span>Ch. ${h.chapter.num}: ${esc(h.chapter.title)}</span>
            </div>
            <div class="excerpt-quote" style="font-size:11.5px;">"...${esc(h.snippet)}..."</div>
          </div>
        `).join("");
    };

    searchBtn.addEventListener("click", doSearch);
    searchInp.addEventListener("keydown", (ev) => { if (ev.key === "Enter") { ev.preventDefault(); doSearch(); } });
  }

  function renderGatesTab(res) {
    const el = document.getElementById("tab-gates");
    const hc = res.hybridCipher;

    const gateCards = res.gates.map(g => {
      const d = g.analysis.distribution;
      return `
        <div class="card">
          <h3>${esc(g.gate)} — ${esc(g.subtitle)}</h3>
          <div class="kv-row"><span class="k">Gate SHA-256</span><span class="v mono-code">${esc(g.hash.slice(0, 24))}…</span></div>
          <div class="kv-row"><span class="k">Confidence</span><span class="v">${g.confidence}%</span></div>
          <div class="progress-bar-wrap"><div class="progress-bar-fill" style="width:${g.confidence}%"></div></div>
          <div style="font-size:11.5px;color:var(--green-soft);margin:8px 0;">${esc(g.summary)}</div>
          <div class="kv-row"><span class="k">Byte Bands (F/E/M/T)</span><span class="v">${d.foundation} / ${d.expansion} / ${d.mastery} / ${d.transcendence}</span></div>
          <div style="font-size:11px;color:var(--green-muted);margin-top:6px;">
            ${g.analysis.namedHits.length
              ? "Signatures: " + g.analysis.namedHits.slice(0, 6).map(h => `[${h.pair}] ${esc(h.meaning)}`).join(" · ")
              : "No override dictionary pairs — pure 4-band distribution."}
          </div>
        </div>
      `;
    }).join("");

    const wordRows = hc.extractedWords.map(w => `
      <tr>
        <td>#${w.index}</td>
        <td class="mono-code">${String(w.block).padStart(9, "0")}</td>
        <td>PDF p.${w.pdfPage}</td>
        <td><strong>${esc(w.word)}</strong></td>
        <td>${w.resonance}</td>
      </tr>
    `).join("");

    el.innerHTML = `
      <div class="cards-grid">${gateCards}</div>

      <div class="card">
        <h3>⚙ Engine 3: Hybrid Book-Cipher + DA-13² (169-Subfold) Synthesis</h3>
        <div class="kv-row"><span class="k">Normalized ISO-8601 Pipe Seed</span><span class="v mono-code">${esc(hc.normalizedSeed)}</span></div>
        <div class="kv-row"><span class="k">Initial Digest D0 (mod 10⁹+7)</span><span class="v mono-code">${hc.D0} (${hc.blockCount} 9-digit blocks)</span></div>
        <div class="kv-row"><span class="k">13-Word Extracted Sequence</span><span class="v">${esc(hc.extractedWords.map(w => w.word).join(" · "))}</span></div>
        <div class="kv-row"><span class="k">FINAL_PASS (Base36+SymCode)</span><span class="v mono-code">${esc(hc.finalPass)}</span></div>
        <div class="kv-row"><span class="k">H_PASS (SHA-256)</span><span class="v mono-code">${esc(hc.hPass)}</span></div>
      </div>

      <div class="table-wrap" style="margin-top:14px;">
        <table>
          <thead><tr><th>#</th><th>9-Digit Block</th><th>PDF Page</th><th>Extracted Word</th><th>Resonance R(w)</th></tr></thead>
          <tbody>${wordRows}</tbody>
        </table>
      </div>
    `;
  }

  function renderMarkdownTab(res) {
    const md = window.DA13Exporter.generateMarkdown(res);
    document.getElementById("tab-markdown").innerHTML = `<pre class="md-preview">${esc(md)}</pre>`;
  }
})();
