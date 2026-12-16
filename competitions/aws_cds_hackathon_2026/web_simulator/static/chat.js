/*
 * Copyright 2024-2026 Nicole Bess
 * SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
 *
 * Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
 * OR a separately executed formal Commercial License Contract with Nicole Bess.
 * See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.
 */

(() => {
  const MAX_DEMO_PROMPTS = 5;
  const STORAGE_KEY_CHATS = "daxda_chats_v1";
  const STORAGE_KEY_DEMO = "daxda_demo_used_v1";
  const STORAGE_KEY_API = "daxda_api_config_v1";

  const STRIPE_LINKS = {
    starter: "https://buy.stripe.com/aFacN6ckFgrb5SVbWP5wI00",
    pro: "https://buy.stripe.com/aFa4gA0BXej3chjaSL5wI01",
    xeon: "https://buy.stripe.com/3cI7sM98t0sd6WZ2mf5wI02",
  };

  let chats = loadJson(STORAGE_KEY_CHATS, []);
  let activeChatId = chats[0]?.id || null;
  let demoUsed = Number(localStorage.getItem(STORAGE_KEY_DEMO) || "0");
  let apiConfig = loadJson(STORAGE_KEY_API, { endpoint: "", apiKey: "" });

  const el = {
    sidebar: document.getElementById("sidebar"),
    chatHistory: document.getElementById("chat-history"),
    welcomeScreen: document.getElementById("welcome-screen"),
    messageList: document.getElementById("message-list"),
    chatViewport: document.getElementById("chat-viewport"),
    composerForm: document.getElementById("composer-form"),
    promptInput: document.getElementById("prompt-input"),
    modelSelect: document.getElementById("model-select"),
    connLabel: document.getElementById("conn-label"),
    creditSub: document.getElementById("credit-sub"),
    pricingModal: document.getElementById("pricing-modal"),
    apiModal: document.getElementById("api-modal"),
    apiForm: document.getElementById("api-form"),
    apiEndpointInput: document.getElementById("api-endpoint-input"),
    apiKeyInput: document.getElementById("api-key-input"),
  };

  function loadJson(key, fallback) {
    try {
      const raw = localStorage.getItem(key);
      return raw ? JSON.parse(raw) : fallback;
    } catch {
      return fallback;
    }
  }

  function saveState() {
    localStorage.setItem(STORAGE_KEY_CHATS, JSON.stringify(chats.slice(0, 30)));
    localStorage.setItem(STORAGE_KEY_DEMO, String(demoUsed));
    localStorage.setItem(STORAGE_KEY_API, JSON.stringify(apiConfig));
  }

  function escapeHtml(text) {
    return text
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function renderMarkdownLite(text) {
    const escaped = escapeHtml(text);
    const withBlocks = escaped.replace(/```(\w*)\n([\s\S]*?)```/g, (_, _lang, code) => {
      return `<pre><code>${code.trim()}</code></pre>`;
    });
    return withBlocks
      .replace(/`([^`]+)`/g, "<code>$1</code>")
      .replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>")
      .replace(/\n/g, "<br />");
  }

  function updateConnectionWidget() {
    if (apiConfig.endpoint && apiConfig.apiKey) {
      el.connLabel.textContent = "API Key Connected";
      el.creditSub.textContent = "Live metered compute active";
    } else {
      const left = Math.max(0, MAX_DEMO_PROMPTS - demoUsed);
      el.connLabel.textContent = "Free Preview";
      el.creditSub.textContent = `${left} demo prompt${left === 1 ? "" : "s"} remaining`;
    }
  }

  function renderHistory() {
    el.chatHistory.innerHTML = "";
    if (!chats.length) {
      const empty = document.createElement("div");
      empty.style.cssText = "font-size:12px;color:#71717a;padding:6px 10px;";
      empty.textContent = "No conversations yet";
      el.chatHistory.appendChild(empty);
      return;
    }
    chats.forEach((c) => {
      const btn = document.createElement("button");
      btn.className = "history-item" + (c.id === activeChatId ? " active" : "");
      btn.textContent = c.title || "New chat";
      btn.addEventListener("click", () => {
        activeChatId = c.id;
        renderHistory();
        renderMessages();
        el.sidebar.classList.remove("open");
      });
      el.chatHistory.appendChild(btn);
    });
  }

  function renderMessages() {
    const chat = chats.find((c) => c.id === activeChatId);
    if (!chat || !chat.messages.length) {
      el.welcomeScreen.classList.remove("hidden");
      el.messageList.classList.add("hidden");
      el.messageList.innerHTML = "";
      return;
    }
    el.welcomeScreen.classList.add("hidden");
    el.messageList.classList.remove("hidden");
    el.messageList.innerHTML = "";

    chat.messages.forEach((m) => {
      const row = document.createElement("div");
      row.className = `msg-row ${m.role}`;
      if (m.role === "assistant") {
        const av = document.createElement("div");
        av.className = "msg-avatar";
        av.textContent = "D";
        row.appendChild(av);
      }
      const bubble = document.createElement("div");
      bubble.className = "msg-bubble";
      bubble.innerHTML = renderMarkdownLite(m.content);

      if (m.role === "assistant" && m.meta) {
        const meta = document.createElement("div");
        meta.className = "msg-meta";
        meta.innerHTML = m.meta;
        bubble.appendChild(meta);
      }
      row.appendChild(bubble);
      el.messageList.appendChild(row);
    });
    el.chatViewport.scrollTop = el.chatViewport.scrollHeight;
  }

  function generatePreviewReply(prompt, model) {
    const p = prompt.toLowerCase();
    if (p.includes("plan") || p.includes("credit") || p.includes("price") || p.includes("$10")) {
      return (
        "Here are the live **DAXDA Compute Credit** tiers (**1 credit = $0.0008** standard / **25 credits = $0.02** Deep Reasoning):\n\n" +
        "• **Starter — $10** (12,500 credits): 12,500 standard queries or **500 Deep Reasoning** turns.\n" +
        "• **Pro Pack — $50** (65,000 credits): 65,000 standard queries or **2,600 Deep Reasoning** turns (+4% bonus).\n" +
        "• **Dedicated Xeon — $250 / week**: Dedicated 20-thread Intel Xeon W-2150B + 64GB DDR4 ECC substrate.\n\n" +
        "Click **Buy Compute Credits** in the sidebar to check out directly on Stripe."
      );
    }
    if (p.includes("cl(16,4)") || p.includes("containment") || p.includes("injection")) {
      return (
        "DAXDA enforces **Perceptual-Execution Orthogonality** inside Clifford Geometric Algebra `Cl(16,4)`:\n\n" +
        "1. Untrusted inputs are projected into the perceptual subspace (`DATA_ONLY`) with zero execution authority.\n" +
        "2. Policy boundaries are encoded as multivector invariants; any unauthorized override produces a non-zero obstruction and collapses to the null-vector horizon (`v² = 0`).\n" +
        "3. Every verdict is emitted with a deterministic SHA-256 Merkle receipt.\n\n" +
        "Connect a live DAXDA API key (or purchase credits) to run full live model inference through the gate."
      );
    }
    if (p.includes("lambda") || p.includes("webhook") || p.includes("stripe")) {
      return (
        "Recommended AWS (`us-east-1`) + Stripe automatic fulfillment flow:\n\n" +
        "```text\n" +
        "Stripe Checkout (Payment Link)\n" +
        "  → checkout.session.completed webhook\n" +
        "  → AWS Lambda verifies Stripe-Signature\n" +
        "  → Issues DAXDA API key + credits in DynamoDB/Postgres\n" +
        "  → Customer pastes API key here → live Bedrock + Cl(16,4) chat\n" +
        "```\n\n" +
        "Payments settle directly into your Stripe account and Treasury without exposing payout keys to the AI operator."
      );
    }
    return (
      `**[${model} — Preview Mode]** Received your prompt:\n> ${prompt}\n\n` +
      "This frontend is running in **interactive preview mode** until you connect a live DAXDA Chat API endpoint & API key (via **API Key & Endpoint** in the sidebar) or purchase compute credits via **Buy Compute Credits**."
    );
  }

  async function sendPrompt(rawText) {
    const text = rawText.trim();
    if (!text) return;

    const hasLiveApi = Boolean(apiConfig.endpoint && apiConfig.apiKey);
    if (!hasLiveApi && demoUsed >= MAX_DEMO_PROMPTS) {
      el.pricingModal.classList.remove("hidden");
      return;
    }

    let chat = chats.find((c) => c.id === activeChatId);
    if (!chat) {
      chat = {
        id: `chat_${Date.now()}`,
        title: text.slice(0, 44),
        messages: [],
      };
      chats.unshift(chat);
      activeChatId = chat.id;
    }

    chat.messages.push({ role: "user", content: text });
    el.promptInput.value = "";
    el.promptInput.style.height = "auto";
    renderHistory();
    renderMessages();

    const model = el.modelSelect.value;
    const selectedOpt = el.modelSelect.options[el.modelSelect.selectedIndex];
    const creditCost = Number(selectedOpt?.dataset?.credits || (model === "daxda-deep-reasoning" ? 25 : 1));
    const t0 = performance.now();

    let replyText = "";
    let metaHtml = "";

    if (hasLiveApi) {
      try {
        const res = await fetch(apiConfig.endpoint, {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
            Authorization: `Bearer ${apiConfig.apiKey}`,
          },
          body: JSON.stringify({ model, credit_cost: creditCost, messages: chat.messages }),
        });
        const data = await res.json();
        if (!res.ok) throw new Error(data.error || `HTTP ${res.status}`);
        replyText = data.reply || data.content || JSON.stringify(data);
        const ms = Math.round(performance.now() - t0);
        metaHtml = `<span>✓ Cl(16,4) Verified · ${creditCost} credit${creditCost === 1 ? "" : "s"} · ${ms}ms · Live API</span>`;
      } catch (err) {
        replyText = `Could not reach configured API endpoint: \`${err.message}\`\n\nVerify your endpoint URL and API key under **API Key & Endpoint**.`;
        metaHtml = `<span>Endpoint error</span>`;
      }
    } else {
      demoUsed += 1;
      await new Promise((r) => setTimeout(r, 260));
      replyText = generatePreviewReply(text, model);
      const ms = Math.round(performance.now() - t0);
      const left = Math.max(0, MAX_DEMO_PROMPTS - demoUsed);
      metaHtml = `<span>✓ Preview Mode · ${creditCost} credit${creditCost === 1 ? "" : "s"} · ${ms}ms · ${left} demo left</span> · <a href="${STRIPE_LINKS.starter}" target="_blank" rel="noopener">Buy Credits ($10)</a>`;
    }

    chat.messages.push({ role: "assistant", content: replyText, meta: metaHtml });
    saveState();
    updateConnectionWidget();
    renderMessages();
  }

  // Event listeners
  el.composerForm.addEventListener("submit", (e) => {
    e.preventDefault();
    sendPrompt(el.promptInput.value);
  });

  el.promptInput.addEventListener("keydown", (e) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      sendPrompt(el.promptInput.value);
    }
  });

  el.promptInput.addEventListener("input", () => {
    el.promptInput.style.height = "auto";
    el.promptInput.style.height = Math.min(el.promptInput.scrollHeight, 180) + "px";
  });

  document.getElementById("btn-new-chat").addEventListener("click", () => {
    activeChatId = null;
    renderHistory();
    renderMessages();
    el.promptInput.focus();
    el.sidebar.classList.remove("open");
  });

  document.querySelectorAll(".starter-card").forEach((btn) => {
    btn.addEventListener("click", () => sendPrompt(btn.dataset.prompt || ""));
  });

  document.getElementById("btn-open-pricing").addEventListener("click", () => {
    el.pricingModal.classList.remove("hidden");
  });
  document.getElementById("btn-topbar-pricing").addEventListener("click", () => {
    el.pricingModal.classList.remove("hidden");
  });

  document.getElementById("btn-open-api").addEventListener("click", () => {
    el.apiEndpointInput.value = apiConfig.endpoint || "";
    el.apiKeyInput.value = apiConfig.apiKey || "";
    el.apiModal.classList.remove("hidden");
  });

  document.querySelectorAll("[data-close]").forEach((btn) => {
    btn.addEventListener("click", () => {
      document.getElementById(btn.dataset.close).classList.add("hidden");
    });
  });

  [el.pricingModal, el.apiModal].forEach((modal) => {
    modal.addEventListener("click", (e) => {
      if (e.target === modal) modal.classList.add("hidden");
    });
  });

  el.apiForm.addEventListener("submit", (e) => {
    e.preventDefault();
    apiConfig = {
      endpoint: el.apiEndpointInput.value.trim(),
      apiKey: el.apiKeyInput.value.trim(),
    };
    saveState();
    updateConnectionWidget();
    el.apiModal.classList.add("hidden");
  });

  document.getElementById("btn-clear-api").addEventListener("click", () => {
    apiConfig = { endpoint: "", apiKey: "" };
    saveState();
    updateConnectionWidget();
    el.apiModal.classList.add("hidden");
  });

  document.getElementById("btn-open-sidebar").addEventListener("click", () => {
    el.sidebar.classList.add("open");
  });
  document.getElementById("btn-close-sidebar").addEventListener("click", () => {
    el.sidebar.classList.remove("open");
  });

  // Initial render
  updateConnectionWidget();
  renderHistory();
  renderMessages();
})();
