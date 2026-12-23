#!/usr/bin/env python3
"""
Builds the isolated Resume Editions from data/editions.json + data/portfolio.json:
  - /               (index.html: Personal Intro + Bio/Hobbies/Essay + General 10-System Showcase)
  - /fintech/       (index.html: FinTech, Banking & Quantitative AI Edition)
  - /healthcare/    (index.html: Healthcare, MedTech & Biotech AI Edition)
  - /enterprise/    (index.html: Retail, Commerce & Enterprise B2B Edition)
  - /brief/         (index.html: Dynamic ?for=<Client>&s=<slugs> Custom Shortlist Edition)
Also renders 1200x630 OpenGraph preview cards for each Edition.
"""

from __future__ import annotations

import html
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

SITE_ROOT = Path(__file__).resolve().parents[1]
EDITIONS_JSON = SITE_ROOT / "data" / "editions.json"
OG_DIR = SITE_ROOT / "assets" / "og"


def esc(v: str) -> str:
    return html.escape(str(v or ""), quote=True)


def load_font(paths: list[str], size: int):
    for p in paths:
        try:
            return ImageFont.truetype(p, size)
        except Exception:
            pass
    return ImageFont.load_default()


def _fit_mono_font(draw: ImageDraw.ImageDraw, text: str, max_w: int = 214, start_size: int = 14, min_size: int = 10):
    paths = ["/System/Library/Fonts/SFNSMono.ttf", "/System/Library/Fonts/Menlo.ttc"]
    for sz in range(start_size, min_size - 1, -1):
        f = load_font(paths, sz)
        if draw.textlength(text, font=f) <= max_w:
            return f
    return load_font(paths, min_size)


def generate_edition_og_card(ed: dict, out_path: Path, accent: str = "#3B82F6") -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    W, H = 1200, 630
    img = Image.new("RGB", (W, H), "#070B14")
    draw = ImageDraw.Draw(img)

    for x in range(0, W, 40):
        draw.line([(x, 0), (x, H)], fill="#10192D", width=1)
    for y in range(0, H, 40):
        draw.line([(0, y), (W, y)], fill="#10192D", width=1)

    draw.rounded_rectangle([28, 28, W - 28, H - 28], radius=24, fill="#0B1120", outline="#1E293B", width=2)
    draw.rectangle([72, 28, 420, 34], fill=accent)
    draw.rectangle([420, 28, 620, 34], fill="#10B981")

    f_mono_xs = load_font(["/System/Library/Fonts/SFNSMono.ttf", "/System/Library/Fonts/Menlo.ttc"], 14)
    f_mono_sm = load_font(["/System/Library/Fonts/SFNSMono.ttf", "/System/Library/Fonts/Menlo.ttc"], 15)
    f_title = load_font(["/System/Library/Fonts/Supplemental/Arial Bold.ttf", "/System/Library/Fonts/HelveticaNeue.ttc"], 40)
    f_sub = load_font(["/System/Library/Fonts/HelveticaNeue.ttc", "/System/Library/Fonts/Supplemental/Arial.ttf"], 20)
    f_kpi = load_font(["/System/Library/Fonts/Supplemental/Arial Bold.ttf", "/System/Library/Fonts/HelveticaNeue.ttc"], 26)

    eyebrow = ed["eyebrow"]
    pill_w = int(draw.textlength(eyebrow, font=f_mono_sm)) + 44
    draw.rounded_rectangle([72, 68, min(W - 72, 72 + pill_w), 108], radius=18, fill="#111C33", outline=accent, width=1)
    draw.text((94, 79), eyebrow, fill="#E2E8F0", font=f_mono_sm)

    draw.text((72, 136), ed["headline"], fill="#F8FAFC", font=f_title)

    words = ed["subheadline"].split()
    lines, cur = [], ""
    for w in words:
        if len(cur) + len(w) + 1 <= 84:
            cur = f"{cur} {w}".strip()
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    for idx, ln in enumerate(lines[:2]):
        draw.text((72, 202 + idx * 30), ln + ("…" if idx == 1 and len(lines) > 2 else ""), fill="#94A3B8", font=f_sub)

    kx = 72
    cols = ["#3B82F6", "#10B981", "#06B6D4", "#A855F7"]
    for i, st in enumerate(ed["stats"][:4]):
        draw.rounded_rectangle([kx, 316, kx + 250, 452], radius=16, fill="#0F172A", outline="#1E293B", width=2)
        draw.rectangle([kx, 336, kx + 5, 432], fill=cols[i % 4])
        draw.text((kx + 20, 344), st["val"], fill="#F8FAFC", font=f_kpi)
        f_lbl = _fit_mono_font(draw, st["lbl"], max_w=214, start_size=14, min_size=10)
        draw.text((kx + 20, 396), st["lbl"], fill="#94A3B8", font=f_lbl)
        kx += 268

    draw.line([(72, 504), (W - 72, 504)], fill="#1E293B", width=2)
    url_txt = f"kenseiamit.github.io{ed['path']}"
    author = "Amit Kumar · @kenseiAmit"
    author_x = W - 72 - draw.textlength(author, font=f_mono_sm)
    draw.text((72, 532), url_txt, fill="#38BDF8", font=f_mono_sm)
    draw.text((author_x, 532), author, fill="#94A3B8", font=f_mono_sm)

    img.save(out_path, "PNG", optimize=True)


def modal_shell_html() -> str:
    return """
  <div class="modal-backdrop" id="caseModalBackdrop" hidden role="dialog" aria-modal="true" aria-labelledby="modalTitle">
    <div class="case-modal">
      <div class="modal-header">
        <div>
          <div class="domain-tag mono" id="modalSubtitle"></div>
          <h2 id="modalTitle" style="margin:4px 0 0;font-size:1.35rem;font-weight:800;">System Architecture</h2>
        </div>
        <button type="button" class="icon-btn" id="modalCloseBtn" aria-label="Close modal">✕</button>
      </div>
      <div class="modal-tabs" id="caseModalTabs">
        <button type="button" class="modal-tab active" data-tab="overview">Architecture &amp; Benchmarks</button>
        <button type="button" class="modal-tab" data-tab="topology">Mermaid Topology</button>
        <button type="button" class="modal-tab" data-tab="telemetry">Charts &amp; Demo</button>
        <button type="button" class="modal-tab" data-tab="run">Quick Start</button>
      </div>
      <div class="modal-content" id="modalBody"></div>
      <div class="modal-footer">
        <div class="mono" style="font-size:0.75rem;color:var(--text-faint);">MIT Licensed · Source-Verified</div>
        <div style="display:flex;gap:8px;flex-wrap:wrap;" id="modalFooterLinks"></div>
      </div>
    </div>
  </div>
  <div id="toastContainer" aria-live="polite"></div>"""


def build_general_home(ed: dict) -> str:
    return f"""<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{esc(ed["title"])}</title>
  <meta name="description" content="{esc(ed["ogDesc"])}" />
  <meta name="author" content="Amit Kumar" />
  <link rel="canonical" href="https://kenseiamit.github.io/" />
  <link rel="icon" type="image/svg+xml" href="assets/favicon.svg" />

  <script>
    (function () {{
      var q = new URLSearchParams(window.location.search);
      var trk = (q.get("track") || "").toLowerCase();
      if (trk === "fintech") {{
        window.location.replace("fintech/");
      }} else if (trk === "healthcare" || trk === "medtech" || trk === "biotech") {{
        window.location.replace("healthcare/");
      }} else if (trk === "mlops" || trk === "cloud" || trk === "enterprise") {{
        window.location.replace("enterprise/");
      }} else if (q.has("track") || q.has("system")) {{
        window.location.replace("#systems");
      }}
    }})();
  </script>

  <meta property="og:type" content="website" />
  <meta property="og:url" content="https://kenseiamit.github.io/" />
  <meta property="og:title" content="{esc(ed["ogTitle"])}" />
  <meta property="og:description" content="{esc(ed["ogDesc"])}" />
  <meta property="og:image" content="https://kenseiamit.github.io/assets/og-card.png" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{esc(ed["ogTitle"])}" />
  <meta name="twitter:description" content="{esc(ed["ogDesc"])}" />
  <meta name="twitter:image" content="https://kenseiamit.github.io/assets/og-card.png" />

  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;600;700&display=swap" rel="stylesheet" />

  <link rel="stylesheet" href="css/styles.css" />
  <link rel="stylesheet" href="css/home.css" />
</head>
<body data-edition="general" data-root=".">
  <header class="site-header">
    <div class="home-shell nav-inner">
      <a href="#top" class="brand" aria-label="Amit Kumar Home">
        <div class="brand-mark mono">AK</div>
        <div class="brand-text">
          <span class="brand-name">Amit Kumar</span>
          <span class="brand-sub mono">@kenseiAmit · Stockholm</span>
        </div>
      </a>

      <nav class="nav-links" aria-label="Primary Navigation">
        <a href="#what-i-do">What I Do</a>
        <a href="#hobbies">Hobbies</a>
        <a href="blog/">Blog</a>
        <a href="#systems">Selected Work</a>
        <a href="#trace-lab">Trace Lab</a>
      </nav>

      <div class="nav-actions">
        <a href="#systems" class="btn btn-primary btn-sm">Selected Work ↓</a>
        <button type="button" class="icon-btn" id="themeToggleBtn" aria-label="Toggle color theme" title="Toggle Light / Dark theme">
          <span id="themeIcon">☾</span>
        </button>
      </div>
    </div>
  </header>

  <main id="top" class="home-shell" style="max-width:1180px;">
    <section class="home-hero">
      <div class="home-kicker mono">
        <span class="pulse-dot" style="width:8px;height:8px;border-radius:50%;background:var(--accent-emerald);display:inline-block;"></span>
        <span>Stockholm, Sweden · IIT Kanpur Dual Degree · Certified Cloud Architect</span>
      </div>

      <h1 class="home-greeting">Hi, I’m Amit.</h1>
      <p class="home-lead">
        I design and build governed Agentic AI systems, AI security guardrails, and cloud-scale MLOps platforms that bridge engineering rigor with real business value.
      </p>

      <div class="home-prose">
        <p>
          Over the past decade across distributed backend engineering, real-time data pipelines, and applied machine learning, my work has centered on one recurring challenge: <strong>turning impressive AI prototypes into deterministic, cost-controlled, and audit-ready software</strong> that teams can safely run in production.
        </p>
        <p>
          I enjoy working right at the seam where architecture meets unit economics and trust—making sure multi-agent workflows know when to use pure code instead of an LLM, when to pause for human sign-off, and how every technical guardrail translates directly to the bottom line.
        </p>
      </div>

      <div class="home-cta-row">
        <a href="#systems" class="btn btn-primary">Explore Selected Architectures ↓</a>
        <a href="https://huggingface.co/spaces/kenseiamit/agentops-governance-sandbox" target="_blank" rel="noopener" class="btn btn-secondary">Try Live Sandbox ↗</a>
      </div>

      <div class="home-links-strip mono">
        <a href="https://www.linkedin.com/in/kenseiamit/" target="_blank" rel="noopener">LinkedIn ↗</a>
        <span>·</span>
        <a href="https://github.com/kenseiAmit" target="_blank" rel="noopener">GitHub (@kenseiAmit) ↗</a>
        <span>·</span>
        <a href="mailto:kenseiamit@gmail.com">kenseiamit@gmail.com</a>
      </div>
    </section>

    <section class="home-section" id="what-i-do">
      <div class="home-sec-kicker mono">01 · What I Do</div>
      <h2 class="home-sec-title">Engineering Focus</h2>
      <p class="home-sec-sub">Three disciplines I combine to take AI and data systems from exploratory notebooks to dependable production infrastructure.</p>
      <div class="pillars-grid">
        <article class="pillar-card">
          <span class="pillar-num mono">PILLAR 01</span>
          <h3>Governed Agentic AI</h3>
          <p>Building multi-agent workflows (<code class="inline-code">MCP</code>, <code class="inline-code">A2A</code>, <code class="inline-code">LangGraph</code>, <code class="inline-code">Google ADK</code>, <code class="inline-code">Claude</code>) bounded by AST sandboxes, deterministic Python math, and human-in-the-loop gates.</p>
        </article>
        <article class="pillar-card">
          <span class="pillar-num mono">PILLAR 02</span>
          <h3>AI Security, Privacy &amp; GRC</h3>
          <p>Hardening GenAI &amp; ML pipelines against prompt injection and data leaks (<code class="inline-code">STRIDE-ML</code>, <code class="inline-code">Bedrock Guardrails</code>), alongside <code class="inline-code">TreeSHAP</code> fairness audits and <code class="inline-code">EU AI Act</code> conformity.</p>
        </article>
        <article class="pillar-card">
          <span class="pillar-num mono">PILLAR 03</span>
          <h3>GPU Serving &amp; Cloud MLOps</h3>
          <p>Designing tiered model routers, sub-2ms semantic caches, <code class="inline-code">DeepSpeed</code> &amp; <code class="inline-code">vLLM/GRPO</code> optimization, and CI evaluation gates across <code class="inline-code">GCP</code>, <code class="inline-code">AWS</code>, and <code class="inline-code">Azure</code>.</p>
        </article>
      </div>
    </section>

    <section class="home-section" id="hobbies">
      <div class="home-sec-kicker mono">02 · Beyond the Keyboard</div>
      <h2 class="home-sec-title">Life &amp; Hobbies</h2>
      <p class="home-sec-sub">Away from system topologies and evaluation harnesses, I spend my time on practices built around movement, musicality, breath, and exploring the world.</p>
      <div class="hobbies-grid">
        <article class="hobby-card"><div class="hobby-icon" aria-hidden="true">🥋</div><div><h3>Martial Arts</h3><p>Practicing discipline, balance, and calm precision under pressure—also the inspiration behind my <code class="inline-code">@kenseiAmit</code> handle, rooted in deliberate craft over brute force.</p></div></article>
        <article class="hobby-card"><div class="hobby-icon" aria-hidden="true">💃</div><div><h3>Bachata &amp; Argentine Tango</h3><p>Social partner dancing in Stockholm and at festivals—an endless study in musicality, subtle communication, and improvising cleanly within shared structure.</p></div></article>
        <article class="hobby-card"><div class="hobby-icon" aria-hidden="true">🪈</div><div><h3>Bamboo Flute</h3><p>Playing acoustic bamboo flute—a quiet, breath-centered creative counterbalance after deep sessions in distributed code and cloud infrastructure.</p></div></article>
        <article class="hobby-card"><div class="hobby-icon" aria-hidden="true">✈️</div><div><h3>Travel</h3><p>Exploring new cities, landscapes, local food scenes, and dance communities across Europe, Asia, and beyond whenever I get the chance to unplug.</p></div></article>
      </div>
    </section>

    <section class="home-section" id="writing">
      <div style="display:flex;justify-content:space-between;align-items:baseline;flex-wrap:wrap;gap:10px;">
        <div class="home-sec-kicker mono">03 · Writing &amp; Field Notes</div>
        <a href="blog/" class="mono" style="font-size:0.78rem;color:var(--accent-blue);font-weight:700;">All Writing →</a>
      </div>
      <h2 class="home-sec-title">Latest Essay</h2>
      <article class="flagship-row-card" style="margin-top:16px;">
        <div>
          <div class="fl-top mono">
            <span class="fl-rank" style="background:rgba(37,99,235,0.12);color:var(--accent-blue);">NEW · 14 MIN READ</span>
            <span class="fl-domain">Agentic AI · Site Reliability · Data Observability</span>
          </div>
          <h3 class="fl-title"><a href="blog/agentic-sre/">Agentic SRE: Seeing What’s Going On (and Fixing It Faster)</a></h3>
          <p class="fl-desc">Why streaming raw log firehoses to an LLM is an anti-pattern—and how to place governed agents between observability alerts and on-call engineers using canonical event contracts, a 6-stage hypothesis loop, <strong>G0–G6 × L0–L4</strong> earned autonomy, and a non-AI policy gate.</p>
          <div class="fl-metrics mono"><span class="fl-chip">Signals &gt; Log Firehose</span><span class="fl-chip">G0–G6 Graded Response</span><span class="fl-chip">Interactive Risk Simulator</span></div>
        </div>
        <div class="fl-actions">
          <a href="blog/agentic-sre/" class="btn btn-primary btn-sm">Read Essay →</a>
          <a href="blog/" class="btn btn-ghost btn-sm">Blog Index →</a>
        </div>
      </article>
    </section>

    <section class="home-section" id="systems">
      <div class="home-sec-kicker mono">04 · Curated Production Showcase (10 Systems · 4 Pillars)</div>
      <h2 class="home-sec-title">Selected Engineering Architectures</h2>
      <p class="home-sec-sub">Filter across all four full-stack engineering pillars—Agents &amp; MCP, RAG/Multimodal &amp; Eval, AI Security &amp; GRC, and GPU Serving/RL &amp; MLOps.</p>
      <div class="filter-pills" id="editionPillarPills" style="margin-bottom:22px;"></div>
      <div class="flagship-grid" id="editionSystemsGrid"></div>
    </section>

    <section class="home-section" id="trace-lab" style="border-bottom:none;">
      <div class="home-sec-kicker mono">05 · Zero-Latency Execution Evidence</div>
      <h2 class="home-sec-title">Interactive Runtime Trace &amp; Guardrail Replay Lab</h2>
      <p class="home-sec-sub">Inspect authentic recorded execution traces, guardrail interventions, FinOps cost ledgers, and GPU benchmarks directly from repository test runs.</p>
      <div class="trace-workbench" style="margin-top:20px;">
        <div class="trace-rail">
          <div class="trace-rail-hdr mono" id="traceRailHdr">Recorded Scenarios</div>
          <div id="traceRailList" style="display:flex;flex-direction:column;gap:8px;"></div>
        </div>
        <div class="trace-stage" id="traceStage"></div>
      </div>
    </section>
  </main>

  <footer class="site-footer">
    <div class="home-shell footer-inner">
      <div>
        <div style="font-weight:800;font-size:1.02rem;">Amit Kumar (@kenseiAmit)</div>
        <div class="mono" style="font-size:0.78rem;color:var(--text-muted);margin-top:4px;">Stockholm, Sweden · IIT Kanpur · AI, Data &amp; Cloud Systems</div>
      </div>
      <div style="display:flex;gap:10px;flex-wrap:wrap;">
        <a href="mailto:kenseiamit@gmail.com" class="btn btn-primary btn-sm mono">kenseiamit@gmail.com</a>
        <a href="https://www.linkedin.com/in/kenseiamit/" target="_blank" rel="noopener" class="btn btn-ghost btn-sm">LinkedIn ↗</a>
        <a href="https://github.com/kenseiAmit" target="_blank" rel="noopener" class="btn btn-ghost btn-sm">GitHub ↗</a>
      </div>
    </div>
  </footer>
  {modal_shell_html()}
  <script type="module" src="js/edition.js"></script>
</body>
</html>
"""


def build_vertical_edition_html(ed: dict, is_brief: bool = False) -> str:
    canonical = f"https://kenseiamit.github.io{ed['path']}"
    og_img = f"https://kenseiamit.github.io/{ed['ogImage']}"
    stats_html = "\n".join(
        f"""          <div class="stat-card">
            <div class="stat-val mono">{esc(st["val"])}</div>
            <div class="stat-label">{esc(st["lbl"])}</div>
            <div class="stat-sub">{esc(st["sub"])}</div>
          </div>"""
        for st in ed["stats"]
    )
    eyebrow_id = ' id="briefEyebrow"' if is_brief else ""
    h1_id = ' id="briefHeading"' if is_brief else ""
    sub_id = ' id="briefSub"' if is_brief else ""
    brief_host = '<div id="briefBuilderHost" hidden></div>' if is_brief else ""

    return f"""<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{esc(ed["title"])}</title>
  <meta name="description" content="{esc(ed["ogDesc"])}" />
  <meta name="author" content="Amit Kumar" />
  <link rel="canonical" href="{esc(canonical)}" />
  <link rel="icon" type="image/svg+xml" href="../assets/favicon.svg" />

  <meta property="og:type" content="website" />
  <meta property="og:url" content="{esc(canonical)}" />
  <meta property="og:title" content="{esc(ed["ogTitle"])}" />
  <meta property="og:description" content="{esc(ed["ogDesc"])}" />
  <meta property="og:image" content="{esc(og_img)}" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{esc(ed["ogTitle"])}" />
  <meta name="twitter:description" content="{esc(ed["ogDesc"])}" />
  <meta name="twitter:image" content="{esc(og_img)}" />

  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;600;700&display=swap" rel="stylesheet" />

  <link rel="stylesheet" href="../css/styles.css" />
</head>
<body data-edition="{esc(ed["id"])}" data-root="..">
  <header class="site-header">
    <div class="container nav-inner">
      <a href="#top" class="brand" aria-label="Amit Kumar">
        <div class="brand-mark mono">AK</div>
        <div class="brand-text">
          <span class="brand-name">Amit Kumar</span>
          <span class="brand-sub mono">@kenseiAmit · Stockholm</span>
        </div>
      </a>

      <nav class="nav-links" aria-label="Primary Navigation">
        <a href="#systems">Selected Systems</a>
        <a href="#trace-lab">Trace Lab</a>
        <a href="../blog/agentic-sre/">Essay</a>
        <a href="https://www.linkedin.com/in/kenseiamit/" target="_blank" rel="noopener">LinkedIn ↗</a>
        <a href="https://github.com/kenseiAmit" target="_blank" rel="noopener">GitHub ↗</a>
      </nav>

      <div class="nav-actions">
        <a href="mailto:kenseiamit@gmail.com" class="btn btn-primary btn-sm">Contact</a>
        <button type="button" class="icon-btn" id="themeToggleBtn" aria-label="Toggle color theme" title="Toggle Dark / Light theme">
          <span id="themeIcon">☾</span>
        </button>
      </div>
    </div>
  </header>

  <main id="top">
    <section class="hero">
      <div class="container">
        <div class="eyebrow mono">
          <span class="pulse-dot"></span>
          <span{eyebrow_id}>{esc(ed["eyebrow"])}</span>
        </div>
        <h1 class="hero-title" style="max-width:860px;"{h1_id}>{esc(ed["headline"])}</h1>
        <p class="hero-role">Amit Kumar · Data, MLOps &amp; Agentic AI Architect · IIT Kanpur · Stockholm, Sweden</p>
        <p class="hero-summary" style="max-width:820px;"{sub_id}>{esc(ed["subheadline"])}</p>

        <div class="hero-ctas" style="margin-bottom:28px;">
          <a href="#systems" class="btn btn-primary">Explore Selected Architectures ↓</a>
          <a href="#trace-lab" class="btn btn-secondary">Runtime Trace Replay Lab</a>
          <a href="mailto:kenseiamit@gmail.com" class="btn btn-ghost mono">kenseiamit@gmail.com</a>
        </div>

        <div class="stats-grid">
{stats_html}
        </div>
      </div>
    </section>

    <section class="section" id="systems">
      <div class="container">
        {brief_host}
        <div class="section-head">
          <div>
            <div class="section-kicker mono">01 · Full-Stack AI Capabilities</div>
            <h2 class="section-title">Selected Production Architectures</h2>
            <p class="section-desc">Organized across all four horizontal pillars—Agents &amp; MCP, RAG &amp; Evaluation, AI Security &amp; GRC, and GPU Serving &amp; MLOps.</p>
          </div>
        </div>
        <div class="filter-pills" id="editionPillarPills" style="margin-bottom:22px;"></div>
        <div class="flagship-grid" id="editionSystemsGrid"></div>
      </div>
    </section>

    <section class="section" id="trace-lab">
      <div class="container">
        <div class="section-head">
          <div>
            <div class="section-kicker mono">02 · Zero-Latency Execution Evidence</div>
            <h2 class="section-title">Interactive Runtime Trace &amp; Guardrail Replay Lab</h2>
            <p class="section-desc">Inspect authentic recorded execution traces, guardrail interventions, and empirical telemetry directly from repository test runs.</p>
          </div>
        </div>
        <div class="trace-workbench">
          <div class="trace-rail">
            <div class="trace-rail-hdr mono" id="traceRailHdr">Recorded Scenarios</div>
            <div id="traceRailList" style="display:flex;flex-direction:column;gap:8px;"></div>
          </div>
          <div class="trace-stage" id="traceStage"></div>
        </div>
      </div>
    </section>
  </main>

  <footer class="site-footer">
    <div class="container footer-inner">
      <div>
        <div style="font-weight:800;font-size:1.05rem;">Amit Kumar</div>
        <div class="mono" style="font-size:0.78rem;color:var(--text-muted);margin-top:4px;">Data, MLOps &amp; Agentic AI Architect · IIT Kanpur · Stockholm, Sweden</div>
      </div>
      <div style="display:flex;gap:10px;flex-wrap:wrap;">
        <a href="mailto:kenseiamit@gmail.com" class="btn btn-primary btn-sm mono">kenseiamit@gmail.com</a>
        <a href="https://www.linkedin.com/in/kenseiamit/" target="_blank" rel="noopener" class="btn btn-ghost btn-sm">LinkedIn ↗</a>
        <a href="https://github.com/kenseiAmit" target="_blank" rel="noopener" class="btn btn-ghost btn-sm">GitHub ↗</a>
      </div>
    </div>
  </footer>
  {modal_shell_html()}
  <script type="module" src="../js/edition.js"></script>
</body>
</html>
"""


def main() -> None:
    cfg = json.loads(EDITIONS_JSON.read_text(encoding="utf-8"))
    editions = cfg["editions"]

    # 1. Build Root / (General Tech & AI)
    gen = editions["general"]
    (SITE_ROOT / "index.html").write_text(build_general_home(gen), encoding="utf-8")
    generate_edition_og_card(gen, SITE_ROOT / "assets" / "og-card.png", accent="#3B82F6")
    print("Generated /index.html + assets/og-card.png")

    # 2. Build Static Domain Editions
    accents = {"fintech": "#10B981", "healthcare": "#06B6D4", "enterprise": "#8B5CF6"}
    for eid in ("fintech", "healthcare", "enterprise"):
        ed = editions[eid]
        out_dir = SITE_ROOT / eid
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "index.html").write_text(build_vertical_edition_html(ed, is_brief=False), encoding="utf-8")
        generate_edition_og_card(ed, SITE_ROOT / ed["ogImage"], accent=accents[eid])
        print(f"Generated /{eid}/index.html + {ed['ogImage']}")

    # 3. Build /brief/ (Dynamic Client Shortlist)
    brief_ed = {
        "id": "brief",
        "path": "/brief/",
        "title": "Amit Kumar (@kenseiAmit) — Tailored AI Architecture Brief",
        "ogTitle": "Amit Kumar (@kenseiAmit) — Tailored AI Architecture Brief",
        "ogDesc": "Focused shortlist of governed production AI, security, and MLOps architectures tailored to your organization.",
        "ogImage": "assets/og/edition-brief.png",
        "eyebrow": "TAILORED CLIENT BRIEF · SELECTED PRODUCTION ARCHITECTURES",
        "headline": "Tailored AI Architecture Brief",
        "subheadline": "Curated shortlist of production AI, multi-agent orchestration, security guardrail, and MLOps systems selected for your team.",
        "stats": [
            {"val": "4 Systems", "lbl": "Focused Client Shortlist", "sub": "Curated to Target Architecture"},
            {"val": "4 Pillars", "lbl": "Full-Stack AI Rigor", "sub": "Agents · RAG · Security · MLOps"},
            {"val": "CI Verified", "lbl": "Reproducible Benchmarks", "sub": "Live Code & Trace Evidence"},
            {"val": "MIT Stack", "lbl": "Production Reference Code", "sub": "Dual-Lens Tech & ROI Proofs"}
        ]
    }
    brief_dir = SITE_ROOT / "brief"
    brief_dir.mkdir(parents=True, exist_ok=True)
    brief_html = build_vertical_edition_html(brief_ed, is_brief=True).replace(
        '<div class="stat-val mono">4 Systems</div>',
        '<div class="stat-val mono" id="briefCountStat">4 Systems</div>',
        1,
    )
    (brief_dir / "index.html").write_text(brief_html, encoding="utf-8")
    generate_edition_og_card(brief_ed, SITE_ROOT / brief_ed["ogImage"], accent="#3B82F6")
    print("Generated /brief/index.html + assets/og/edition-brief.png")


if __name__ == "__main__":
    main()
