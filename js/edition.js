/* ==========================================================================
   Shared Edition Portfolio Controller (/, /fintech/, /healthcare/, /enterprise/, /brief/)
   Zero-Distraction Isolation · 4 Horizontal Pillars · Closed-Loop Case Study Lock
   ========================================================================== */

import "./grid-warp.js";

const DOMAIN_TO_PILLAR = {
  "multi-agent-mcp": "agents",
  "llmops-eval": "rag-multimodal",
  "fintech-ai": "agents",
  "ai-security-grc": "security-grc",
  "mlops-pipelines": "infra-mlops",
  "cloud-swe": "infra-mlops",
  "healthcare-lifesciences": "infra-mlops"
};

const state = {
  portfolio: null,
  editionsCfg: null,
  editionId: document.body?.dataset?.edition || "general",
  activePillar: "all",
  activeTraceId: null,
  systems: [],
  traces: [],
  modalSlug: null,
  modalTab: "overview",
  mermaidModule: null
};

const ROOT = document.body?.dataset?.root || ".";
const relUrl = (u) => {
  if (!u || /^(https?:|mailto:|data:|#)/.test(u)) return u;
  return `${ROOT}/${u.replace(/^\/+/, "")}`;
};

const esc = (str) =>
  String(str ?? "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#39;");

const richText = (str) =>
  esc(str).replace(/`([^`]+)`/g, '<code class="inline-code">$1</code>');

function showToast(msg) {
  const container = document.getElementById("toastContainer");
  if (!container) return;
  const el = document.createElement("div");
  el.className = "toast mono";
  el.textContent = msg;
  container.innerHTML = "";
  container.appendChild(el);
  setTimeout(() => {
    if (el.parentNode) el.remove();
  }, 2400);
}

async function copyText(text, label = "Copied to clipboard") {
  try {
    await navigator.clipboard.writeText(text);
    showToast(label);
  } catch {
    const ta = document.createElement("textarea");
    ta.value = text;
    document.body.appendChild(ta);
    ta.select();
    document.execCommand("copy");
    ta.remove();
    showToast(label);
  }
}

/* ==========================================================================
   Theme Management
   ========================================================================== */

const THEME_STORAGE_KEY = "ak_portfolio_theme_v2";

function initTheme() {
  localStorage.removeItem("ak_portfolio_theme");
  const saved = localStorage.getItem(THEME_STORAGE_KEY);
  const theme = saved === "light" || saved === "dark" ? saved : "light";
  applyTheme(theme, false);
}

function applyTheme(theme, persist = true) {
  document.documentElement.setAttribute("data-theme", theme);
  if (persist) localStorage.setItem(THEME_STORAGE_KEY, theme);
  const icon = document.getElementById("themeIcon");
  if (icon) icon.textContent = theme === "dark" ? "☀" : "☾";
  if (state.modalSlug && state.modalTab === "topology") {
    renderModalBody();
  }
}

/* ==========================================================================
   Case Study URL Context Lock (?ed=<edition>)
   ========================================================================== */

function caseStudyUrl(slug, biz = false) {
  const suffix = biz ? "business/" : "";
  const edParam = state.editionId && state.editionId !== "general" ? `?ed=${encodeURIComponent(state.editionId)}` : "?ed=general";
  return relUrl(`projects/${esc(slug)}/${suffix}${edParam}`);
}

function persistEditionContext() {
  try {
    sessionStorage.setItem("ak_active_edition", state.editionId);
    if (state.editionId === "brief") {
      sessionStorage.setItem("ak_brief_query", window.location.search || "");
    }
  } catch {
    // ignore storage errors
  }
}

function resolveBriefSystems() {
  const params = new URLSearchParams(window.location.search);
  const forClient = (params.get("for") || "").trim();
  const rawList = (params.get("s") || params.get("systems") || "").trim();

  if (forClient) {
    const h = document.getElementById("briefHeading");
    const ey = document.getElementById("briefEyebrow");
    const sub = document.getElementById("briefSub");
    if (h) h.textContent = `Tailored AI Architecture Brief — ${forClient}`;
    if (ey) ey.textContent = `BESPOKE CLIENT EDITION · PREPARED FOR ${forClient.toUpperCase()}`;
    if (sub) sub.textContent = `Focused shortlist of production systems selected specifically for ${forClient}, spanning architecture, safety guardrails, and unit economics.`;
    document.title = `Amit Kumar (@kenseiAmit) — Tailored Brief for ${forClient}`;
  }

  const allSys = state.portfolio.systems;
  if (!rawList) {
    // Default showcase shortlist if /brief/ opened bare
    return state.editionsCfg.editions.general.items.slice(0, 4).map((it) => {
      const sys = allSys.find((s) => s.slug === it.slug);
      return sys ? { ...sys, _pillarId: it.pillar } : null;
    }).filter(Boolean);
  }

  const tokens = rawList.split(",").map((t) => t.trim().toLowerCase()).filter(Boolean);
  const picked = [];
  const seen = new Set();
  for (const tok of tokens) {
    const match =
      allSys.find((s) => s.slug.toLowerCase() === tok) ||
      allSys.find((s) => s.slug.toLowerCase().startsWith(tok)) ||
      allSys.find((s) => s.slug.toLowerCase().includes(tok));
    if (match && !seen.has(match.slug)) {
      seen.add(match.slug);
      picked.push({
        ...match,
        _pillarId: DOMAIN_TO_PILLAR[match.domainId] || "agents"
      });
    }
  }
  return picked;
}

function initEditionData() {
  const allSys = state.portfolio.systems;
  if (state.editionId === "brief") {
    state.systems = resolveBriefSystems();
    const pickedSlugs = new Set(state.systems.map((s) => s.slug));
    state.traces = state.portfolio.traces.filter((t) => pickedSlugs.has(t.systemSlug));
    if (document.getElementById("briefCountStat")) {
      document.getElementById("briefCountStat").textContent = `${state.systems.length} Systems`;
    }
    if (new URLSearchParams(window.location.search).has("builder") || window.location.hash === "#builder") {
      renderBriefBuilder();
    }
  } else {
    const ed = state.editionsCfg.editions[state.editionId] || state.editionsCfg.editions.general;
    state.systems = ed.items
      .map((item) => {
        const sys = allSys.find((s) => s.slug === item.slug);
        return sys ? { ...sys, _pillarId: item.pillar } : null;
      })
      .filter(Boolean);
    const traceSet = new Set(ed.traces || []);
    state.traces = state.portfolio.traces.filter((t) => traceSet.has(t.id));
  }
  state.activeTraceId = state.traces[0]?.id || null;
  persistEditionContext();
}

/* ==========================================================================
   Horizontal Pillar Filters & Curated Bento Grid
   ========================================================================== */

function getPillarMeta(id) {
  return state.editionsCfg.pillars.find((p) => p.id === id) || state.editionsCfg.pillars[0];
}

function renderPillarFilters() {
  const wrap = document.getElementById("editionPillarPills");
  if (!wrap) return;
  const pillars = state.editionsCfg.pillars;
  wrap.innerHTML = pillars
    .map((p) => {
      const cnt = p.id === "all" ? state.systems.length : state.systems.filter((s) => s._pillarId === p.id).length;
      if (p.id !== "all" && cnt === 0) return "";
      const active = state.activePillar === p.id ? "active" : "";
      const label = p.id === "all" ? `All ${cnt} Systems` : `${p.num} · ${p.label} (${cnt})`;
      return `<button type="button" class="filter-pill ${active}" data-pillar="${esc(p.id)}">${esc(label)}</button>`;
    })
    .join("");

  wrap.querySelectorAll("[data-pillar]").forEach((btn) => {
    btn.addEventListener("click", () => {
      state.activePillar = btn.getAttribute("data-pillar");
      renderPillarFilters();
      renderEditionSystems();
    });
  });
}

function findTraceForSystem(slug) {
  return state.traces.find((t) => t.systemSlug === slug) || null;
}

function normalizeGalleryUrl(item) {
  if (!item) return "";
  return typeof item === "string" ? item : item.url || "";
}

function normalizeGalleryCaption(item, idx, fallbackTitle) {
  if (item && typeof item === "object" && item.caption) return item.caption;
  return `${fallbackTitle} · Chart ${idx + 1}`;
}

function renderEditionSystems() {
  const grid = document.getElementById("editionSystemsGrid");
  if (!grid) return;

  const list =
    state.activePillar === "all"
      ? state.systems
      : state.systems.filter((s) => s._pillarId === state.activePillar);

  grid.innerHTML = list
    .map((sys, idx) => {
      const isHeroSpan = idx === 0 && list.length % 2 === 1;
      const hasFullCaseStudy = Boolean(sys.flagship || sys.hasCaseStudy);
      const pillar = getPillarMeta(sys._pillarId);
      const linkedTrace = findTraceForSystem(sys.slug);
      const chartCount = (sys.gallery || []).length;

      return `
        <article class="flagship-card ${isHeroSpan ? "hero-span" : ""}">
          ${
            hasFullCaseStudy
              ? `<a href="${caseStudyUrl(sys.slug, false)}" class="card-media" title="Open ${esc(sys.title)} full case study">`
              : `<div class="card-media" data-open-system="${esc(sys.slug)}" title="Inspect ${esc(sys.title)} architecture & charts">`
          }
            <img src="${esc(relUrl(sys.primaryImage))}" alt="${esc(sys.title)} blueprint" loading="${idx < 2 ? "eager" : "lazy"}" />
            <div class="media-badges mono">
              <span class="pill pill-dark">${esc(pillar.num)} · ${esc(pillar.label)}</span>
              <span style="display:flex;gap:6px;">
                ${hasFullCaseStudy ? `<span class="pill pill-dark">★ Dual-Lens Case Study</span>` : ""}
                ${sys.ci ? `<span class="pill pill-ci">✓ CI Passing</span>` : ""}
              </span>
            </div>
          ${hasFullCaseStudy ? `</a>` : `</div>`}

          <div class="card-body">
            <div class="card-meta-row">
              <span class="domain-tag mono">
                <span class="domain-dot" style="background:${esc(pillar.color)}"></span>
                ${esc(sys.domainName)}
              </span>
              <span class="mono" style="font-size:0.72rem;color:var(--text-faint);">${esc(sys.slug)}</span>
            </div>

            ${
              hasFullCaseStudy
                ? `<h3 class="card-title"><a href="${caseStudyUrl(sys.slug, false)}">${esc(sys.title)}</a></h3>`
                : `<h3 class="card-title" data-open-system="${esc(sys.slug)}">${esc(sys.title)}</h3>`
            }
            <p class="card-summary">${richText(sys.summary)}</p>

            <div class="kpi-row mono">
              ${sys.metrics.map((m) => `<span class="kpi-chip">${esc(m)}</span>`).join("")}
            </div>

            <div class="tradeoff-box">
              <strong class="mono">Key Architectural Decision</strong>
              ${richText(sys.tradeoff)}
            </div>

            <div class="stack-row mono">
              ${sys.stack.slice(0, 7).map((st) => `<span class="stack-chip">${esc(st)}</span>`).join("")}
            </div>

            <div class="card-actions">
              ${
                hasFullCaseStudy
                  ? `<a href="${caseStudyUrl(sys.slug, false)}" class="btn btn-primary btn-sm">Tech Case Study →</a>
                     <a href="${caseStudyUrl(sys.slug, true)}" class="btn btn-secondary btn-sm">📈 Business Value &amp; ROI →</a>
                     <button type="button" class="btn btn-ghost btn-sm" data-open-system="${esc(sys.slug)}">Quick Spec (${chartCount})</button>`
                  : `<button type="button" class="btn btn-primary btn-sm" data-open-system="${esc(sys.slug)}">Architecture &amp; Charts (${chartCount})</button>`
              }
              ${
                linkedTrace
                  ? `<button type="button" class="btn btn-ghost btn-sm" data-jump-trace="${esc(linkedTrace.id)}">Replay Trace</button>`
                  : ""
              }
              <a href="${esc(sys.repoUrl)}" target="_blank" rel="noopener" class="btn btn-ghost btn-sm">GitHub ↗</a>
              ${
                sys.liveUrl
                  ? `<a href="${esc(sys.liveUrl)}" target="_blank" rel="noopener" class="btn btn-ghost btn-sm mono">Live API ↗</a>`
                  : ""
              }
            </div>
          </div>
        </article>
      `;
    })
    .join("");

  bindTriggers(grid);
}

/* ==========================================================================
   Runtime Trace Replay Lab (Scoped to Active Edition)
   ========================================================================== */

function renderTraceLab() {
  const section = document.getElementById("trace-lab");
  const rail = document.getElementById("traceRailList");
  const stage = document.getElementById("traceStage");
  if (!rail || !stage) return;

  if (!state.traces.length) {
    if (section) section.hidden = true;
    return;
  }
  if (section) section.hidden = false;

  const hdr = document.getElementById("traceRailHdr");
  if (hdr) hdr.textContent = `Recorded Scenarios (${state.traces.length})`;

  rail.innerHTML = state.traces
    .map((tr) => {
      const active = tr.id === state.activeTraceId ? "active" : "";
      const toneClass = tr.badgeTone === "danger" ? "danger" : tr.badgeTone === "warn" ? "warn" : "success";
      return `
        <button type="button" class="trace-btn ${active}" data-trace-id="${esc(tr.id)}">
          <div class="trace-btn-top">
            <span class="trace-badge ${toneClass} mono">${esc(tr.badge)}</span>
          </div>
          <div class="trace-btn-title">${esc(tr.title)}</div>
          <div class="trace-btn-sub mono">${esc(tr.systemSlug)}</div>
        </button>
      `;
    })
    .join("");

  rail.querySelectorAll("[data-trace-id]").forEach((btn) => {
    btn.addEventListener("click", () => {
      state.activeTraceId = btn.getAttribute("data-trace-id");
      renderTraceLab();
    });
  });

  const tr = state.traces.find((t) => t.id === state.activeTraceId) || state.traces[0];
  const toneClass = tr.badgeTone === "danger" ? "danger" : tr.badgeTone === "warn" ? "warn" : "success";
  const rawJson = JSON.stringify(tr.rawPayload, null, 2);

  stage.innerHTML = `
    <div class="trace-stage-head">
      <div>
        <div style="display:flex;align-items:center;gap:8px;margin-bottom:6px;">
          <span class="trace-badge ${toneClass} mono">${esc(tr.badge)}</span>
          <span class="mono" style="font-size:0.74rem;color:var(--text-faint);">${esc(tr.subtitle)}</span>
        </div>
        <h3>${esc(tr.title)}</h3>
      </div>
      <div style="display:flex;gap:8px;flex-wrap:wrap;">
        <button type="button" class="btn btn-secondary btn-sm" data-open-system="${esc(tr.systemSlug)}">Inspect System</button>
      </div>
    </div>

    <div class="trace-prompt-box">
      <strong class="mono">INPUT / TRIGGER PAYLOAD</strong>
      <div>${richText(tr.prompt)}</div>
      <div style="margin-top:8px;padding-top:8px;border-top:1px dashed var(--border-subtle);color:var(--text-primary);">
        <span class="mono" style="font-size:0.72rem;color:var(--text-muted);margin-right:6px;">VERIFIED OUTCOME:</span>
        ${richText(tr.outcome)}
      </div>
    </div>

    <div class="trace-kpis">
      ${tr.kpis.map((k) => `<div class="trace-kpi"><div class="tk-lbl mono">${esc(k.label)}</div><div class="tk-val">${esc(k.value)}</div></div>`).join("")}
    </div>

    <div class="trace-steps">
      ${tr.steps
        .map((st, i) => {
          const isBlock = st.status === "blocked";
          const isPause = st.status === "paused";
          const dotColor = isBlock ? "var(--accent-red)" : isPause ? "var(--accent-amber)" : "var(--accent-emerald)";
          return `
            <div class="trace-step">
              <div class="step-idx mono" style="border-color:${dotColor};color:${dotColor};">${i + 1}</div>
              <div>
                <div class="step-head">
                  <span class="step-name">${richText(st.stage)}</span>
                  <span class="step-lat mono">${esc(st.latency)} · ${esc(st.status).toUpperCase()}</span>
                </div>
                <p class="step-detail">${richText(st.detail)}</p>
              </div>
            </div>
          `;
        })
        .join("")}
    </div>

    <div class="raw-json-panel">
      <div class="raw-json-bar mono">
        <span>Authentic Recorded Artifact</span>
        <button type="button" class="icon-btn mono" id="copyTraceJsonBtn" style="height:26px;font-size:0.72rem;">Copy JSON</button>
      </div>
      <pre class="raw-json-pre mono">${esc(rawJson)}</pre>
    </div>
  `;

  document.getElementById("copyTraceJsonBtn")?.addEventListener("click", () => {
    copyText(rawJson, "Copied trace JSON");
  });
  bindTriggers(stage);
}

/* ==========================================================================
   Quick-Inspect System Modal (Reusing Portfolio Modal Styling)
   ========================================================================== */

function openModal(slug, tab = "overview") {
  const sys = state.systems.find((s) => s.slug === slug) || state.portfolio.systems.find((s) => s.slug === slug);
  if (!sys) return;
  state.modalSlug = sys.slug;
  state.modalTab = tab;

  const backdrop = document.getElementById("caseModalBackdrop");
  const titleEl = document.getElementById("modalTitle");
  const subEl = document.getElementById("modalSubtitle");
  const footEl = document.getElementById("modalFooterLinks");

  if (titleEl) titleEl.textContent = sys.title;
  if (subEl) subEl.textContent = `${sys.domainName} · ${sys.slug} · ${sys.language}`;

  const hasCs = Boolean(sys.flagship || sys.hasCaseStudy);
  if (footEl) {
    footEl.innerHTML = `
      ${hasCs ? `<a href="${caseStudyUrl(sys.slug, false)}" class="btn btn-secondary btn-sm">Tech Case Study →</a>
                 <a href="${caseStudyUrl(sys.slug, true)}" class="btn btn-secondary btn-sm">📈 ROI →</a>` : ""}
      <a href="${esc(sys.repoUrl)}" target="_blank" rel="noopener" class="btn btn-primary btn-sm">Open GitHub Repository ↗</a>
    `;
  }
  const chartCount = (sys.gallery || []).length || (sys.primaryImage ? 1 : 0);
  document.querySelectorAll("#caseModalTabs .modal-tab").forEach((b) => {
    const t = b.getAttribute("data-tab");
    if (t === "telemetry") {
      b.textContent = `Charts & Demo (${chartCount})`;
    }
    b.classList.toggle("active", t === state.modalTab);
  });
  renderModalBody();
  if (backdrop) {
    backdrop.hidden = false;
    document.body.style.overflow = "hidden";
  }
}

function closeModal() {
  state.modalSlug = null;
  const backdrop = document.getElementById("caseModalBackdrop");
  if (backdrop) backdrop.hidden = true;
  document.body.style.overflow = "";
}

async function renderModalBody() {
  const body = document.getElementById("modalBody");
  const sys = state.portfolio.systems.find((s) => s.slug === state.modalSlug);
  if (!body || !sys) return;

  if (state.modalTab === "overview") {
    body.innerHTML = `
      <p style="font-size:0.95rem;margin-top:0;">${richText(sys.summary)}</p>
      <div class="kpi-row mono" style="margin:14px 0 18px;">
        ${sys.metrics.map((m) => `<span class="kpi-chip">${esc(m)}</span>`).join("")}
      </div>
      <div class="tradeoff-box" style="margin-bottom:18px;">
        <strong class="mono">Key Architectural Decision</strong>
        ${richText(sys.tradeoff)}
      </div>
      <div class="modal-section">
        <h4>Verified Engineering Highlights</h4>
        <ul style="margin:0;padding-left:18px;display:flex;flex-direction:column;gap:8px;font-size:0.88rem;">
          ${sys.highlights.map((h) => `<li>${richText(h)}</li>`).join("")}
        </ul>
      </div>
    `;
  } else if (state.modalTab === "topology") {
    const blocks = (sys.mermaids || []).map((m) => `<div class="mermaid-stage" data-mermaid="${esc(m)}"><pre class="mono" style="text-align:left;font-size:0.78rem;overflow:auto;">${esc(m)}</pre></div>`).join("");
    body.innerHTML = `<div class="modal-section"><h4>System Topology</h4>${blocks}</div>`;
    try {
      if (!state.mermaidModule) {
        const m = await import("https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs");
        state.mermaidModule = m.default;
      }
      const theme = document.documentElement.getAttribute("data-theme") === "light" ? "default" : "dark";
      state.mermaidModule.initialize({ startOnLoad: false, securityLevel: "strict", theme, fontFamily: "Inter, system-ui, sans-serif" });
      const nodes = body.querySelectorAll("[data-mermaid]");
      for (let i = 0; i < nodes.length; i++) {
        const { svg } = await state.mermaidModule.render(`ed_mmd_${i}_${Date.now()}`, nodes[i].getAttribute("data-mermaid"));
        nodes[i].innerHTML = svg;
      }
    } catch {
      // Fallback pre remains visible offline
    }
  } else if (state.modalTab === "telemetry") {
    const rawGal = (sys.gallery || []).length ? sys.gallery : (sys.primaryImage ? [sys.primaryImage] : []);
    const items = rawGal
      .map((item, i) => ({
        url: normalizeGalleryUrl(item),
        caption: normalizeGalleryCaption(item, i, sys.title)
      }))
      .filter((x) => Boolean(x.url));
    body.innerHTML = `
      ${sys.liveDemoSvg ? `<div class="modal-section"><h4>Recorded Execution Trace</h4><div class="gallery-card"><img src="${esc(relUrl(sys.liveDemoSvg))}" alt="${esc(sys.title)} live execution trace" /></div></div>` : ""}
      <div class="modal-section">
        <h4>Architecture &amp; Empirical Charts (${items.length})</h4>
        <div class="gallery-grid" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:14px;">
          ${items
            .map(
              (it, i) => `
              <figure class="gallery-figure" style="margin:0;">
                <a href="${esc(relUrl(it.url))}" target="_blank" rel="noopener" title="Open full-resolution chart">
                  <img src="${esc(relUrl(it.url))}" alt="${esc(it.caption)}" loading="${i < 2 ? "eager" : "lazy"}" style="width:100%;display:block;border-radius:10px 10px 0 0;" />
                </a>
                <figcaption class="gallery-caption mono">${String(i + 1).padStart(2, "0")} · ${esc(it.caption)} (Full-Res ↗)</figcaption>
              </figure>`
            )
            .join("")}
        </div>
      </div>
    `;
  } else if (state.modalTab === "run") {
    const qs = sys.quickStart || `git clone ${sys.repoUrl}.git\ncd ${sys.slug}`;
    body.innerHTML = `
      <div class="modal-section">
        <h4>Quick Start Commands</h4>
        <div class="raw-json-panel">
          <div class="raw-json-bar mono"><span>Bash</span><button type="button" class="icon-btn mono" id="copyModalQsBtn" style="height:26px;font-size:0.72rem;">Copy</button></div>
          <pre class="raw-json-pre mono" style="color:#E2E8F0;">${esc(qs)}</pre>
        </div>
      </div>
    `;
    document.getElementById("copyModalQsBtn")?.addEventListener("click", () => copyText(qs, "Copied quick start"));
  }
}

/* ==========================================================================
   /brief/ Interactive Link Builder (?builder=1 or #builder)
   ========================================================================== */

function renderBriefBuilder() {
  const host = document.getElementById("briefBuilderHost");
  if (!host) return;
  host.hidden = false;
  const checks = state.portfolio.systems
    .map((s) => `<label style="display:flex;align-items:center;gap:8px;font-size:0.82rem;cursor:pointer;">
      <input type="checkbox" class="brief-pick" value="${esc(s.slug)}" />
      <span><strong>${esc(s.title)}</strong> <span class="mono" style="color:var(--text-faint);">(${esc(s.domainName)})</span></span>
    </label>`)
    .join("");

  host.innerHTML = `
    <div style="padding:20px;border-radius:14px;background:var(--bg-card);border:1px solid var(--border-subtle);margin-bottom:28px;">
      <div class="mono" style="font-size:0.76rem;color:var(--accent-blue);margin-bottom:8px;">PRIVATE LINK GENERATOR (/brief/?builder=1)</div>
      <div style="display:flex;gap:10px;flex-wrap:wrap;margin-bottom:14px;">
        <input id="builderClientInput" class="search-input" style="max-width:320px;" placeholder="Client / Company Name (e.g., Vattenfall)" />
        <button type="button" class="btn btn-primary btn-sm" id="builderCopyBtn">Copy Tailored /brief/ URL</button>
      </div>
      <div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:8px;max-height:260px;overflow:auto;padding-right:6px;">
        ${checks}
      </div>
    </div>
  `;

  document.getElementById("builderCopyBtn")?.addEventListener("click", () => {
    const client = (document.getElementById("builderClientInput")?.value || "").trim();
    const slugs = Array.from(host.querySelectorAll(".brief-pick:checked")).map((c) => c.value);
    if (!slugs.length) {
      showToast("Select at least 1 system first");
      return;
    }
    const url = new URL(window.location.href.split("?")[0].split("#")[0]);
    if (client) url.searchParams.set("for", client);
    url.searchParams.set("s", slugs.join(","));
    copyText(url.toString(), "Copied tailored client URL");
    window.location.href = url.toString();
  });
}

function bindTriggers(scope) {
  scope.querySelectorAll("[data-open-system]").forEach((el) => {
    el.addEventListener("click", () => openModal(el.getAttribute("data-open-system"), "overview"));
  });
  scope.querySelectorAll("[data-jump-trace]").forEach((el) => {
    el.addEventListener("click", () => {
      state.activeTraceId = el.getAttribute("data-jump-trace");
      renderTraceLab();
      document.getElementById("trace-lab")?.scrollIntoView({ behavior: "smooth" });
    });
  });
}

async function bootEdition() {
  initTheme();
  document.getElementById("themeToggleBtn")?.addEventListener("click", () => {
    const cur = document.documentElement.getAttribute("data-theme") || "light";
    applyTheme(cur === "dark" ? "light" : "dark", true);
  });

  document.getElementById("modalCloseBtn")?.addEventListener("click", closeModal);
  document.getElementById("caseModalBackdrop")?.addEventListener("click", (e) => {
    if (e.target.id === "caseModalBackdrop") closeModal();
  });
  document.querySelectorAll("#caseModalTabs .modal-tab").forEach((btn) => {
    btn.addEventListener("click", () => {
      state.modalTab = btn.getAttribute("data-tab");
      document.querySelectorAll("#caseModalTabs .modal-tab").forEach((b) => {
        b.classList.toggle("active", b.getAttribute("data-tab") === state.modalTab);
      });
      renderModalBody();
    });
  });
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && state.modalSlug) closeModal();
  });

  const [pRes, eRes] = await Promise.all([
    fetch(relUrl("data/portfolio.json")),
    fetch(relUrl("data/editions.json"))
  ]);
  state.portfolio = await pRes.json();
  state.editionsCfg = await eRes.json();

  initEditionData();
  renderPillarFilters();
  renderEditionSystems();
  renderTraceLab();
}

bootEdition();
