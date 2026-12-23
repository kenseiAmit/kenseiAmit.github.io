#!/usr/bin/env python3
"""
Structured Business Value, Feature-to-ROI Traceability Matrices, Value-Chain Diagrams,
Stakeholder Sign-Off Briefs, and Unit-Economics Simulator configs for all 9 Flagships + 2 Deep-Dive Case Studies.
Every metric is anchored to verified repository benchmarks with zero employer references.
"""

from __future__ import annotations

BUSINESS_SPECS: dict[str, dict] = {
    "guarded-salesops-agent-runtime": {
        "bizKicker": "BUSINESS VALUE & ROI · REVENUE OPERATIONS & AGENT SECURITY",
        "bizHeadline": "Unblocking Self-Serve CRM AI Without Customer Comms Liability, Token Waste, or GDPR Log Leaks",
        "executiveSummary": (
            "Enterprise SalesOps teams want AI agents that answer pipeline analytics and draft customer outreach in seconds, "
            "but security and legal teams routinely block deployment over three commercial risks: hallucinated pricing/contract emails "
            "sent directly to prospects, prompt-injected exposure of internal HR/payroll records, and raw customer PII leaked into log files. "
            "This runtime eliminates all three blockers in deterministic Python middleware—converting an unshippable PoC into an auditable revenue-enablement platform."
        ),
        "bizKpis": [
            {"val": "$0 Billed", "lbl": "Blocked-Attack Token Spend", "sub": "Pre-LLM InputGuardrail Short-Circuit"},
            {"val": "0 Sent", "lbl": "Unapproved Customer Emails", "sub": "Mandatory HITL Outbound Gate"},
            {"val": "0 Bytes", "lbl": "GDPR / CCPA Log Exposure", "sub": "237 Runs Pre-Write Scrubbed"},
            {"val": "< 10 ms", "lbl": "Self-Serve CRM Analytics", "sub": "Zero-Container AST Sandbox"}
        ],
        "pilotTrap": {
            "title": "Why Naive CRM Agent Pilots Get Vetoed Before Launch",
            "points": [
                "System-prompt safety rules (`'Do not share salaries'`) fail under paraphrase jailbreaks, creating insider-data and employment-law liability.",
                "Autonomous SMTP/API email tools risk binding the business to hallucinated enterprise discounts or unauthorized SLA commitments.",
                "Unconstrained Python `exec()` analytics expose host environment credentials (`os.environ`) and adjacent tenant records.",
                "Even when HTTP responses are filtered, raw completions written to trace logs create silent GDPR/CCPA data-breach remediation costs."
            ]
        },
        "prodOutcome": {
            "title": "Commercial Outcomes Delivered by This Architecture",
            "points": [
                "Sales reps get instant self-serve pipeline rollups (`< 10 ms` AST execution) without waiting on RevOps analyst CSV queues.",
                "Adversarial or off-policy prompts terminate before LLM invocation—`0` frontier tokens consumed on abusive traffic.",
                "100% of outbound prospect drafting is automated while preserving human accountability (`HITLGate`) on external transmission.",
                "Compliance & SecOps receive deterministic `14/14` CI regression proof and PII-clean JSONL audit trails on every release."
            ]
        },
        "featureValueMap": [
            {
                "feature": "3-Tier Deterministic Guardrail Middleware",
                "files": ["src/salesops_agent/guardrails/input_guardrails.py", "src/salesops_agent/guardrails/tool_guardrails.py", "src/salesops_agent/guardrails/output_guardrails.py"],
                "riskEliminated": "Prompt jailbreaks exposing executive compensation/layoff data & burning LLM API budget on abusive probes.",
                "lever": "FinOps & Brand Shield",
                "leverTone": "emerald",
                "impact": "`100%` adversarial block rate (`14/14` evals) with **`0` LLM tokens billed** on short-circuited ingress attacks."
            },
            {
                "feature": "AST-Constrained Analytical Python Sandbox",
                "files": ["src/salesops_agent/tools/sandbox_tool.py", "src/salesops_agent/tools/restricted_tools.py"],
                "riskEliminated": "Remote code execution (RCE) via raw `exec()` OR paying per-execution cloud microVM cold-start fees for simple CRM math.",
                "lever": "Analyst Velocity & Infra Cost",
                "leverTone": "blue",
                "impact": "Delivers ad-hoc deal/territory aggregations in **`< 10 ms`** at **`$0` sandbox infra cost** with imports & dunders locked out."
            },
            {
                "feature": "Split `draft_email` vs. Mandatory `HITLGate` `send_email`",
                "files": ["src/salesops_agent/hitl/gate.py", "src/salesops_agent/tools/email_tool.py"],
                "riskEliminated": "Autonomous agent emailing hallucinated pricing discounts or inaccurate contract terms directly to enterprise buyers.",
                "lever": "Revenue & Legal Protection",
                "leverTone": "amber",
                "impact": "Captures ~`80%` rep drafting time savings while keeping **unauthorized external commitment risk at `0`**."
            },
            {
                "feature": "Pre-Serialization Recursive PII Trace Redaction",
                "files": ["src/salesops_agent/observability/tracer.py", "src/salesops_agent/observability/logger.py"],
                "riskEliminated": "Secondary GDPR/CCPA privacy violations from SSNs, personal emails, or HR figures written into observability storage.",
                "lever": "Compliance & Audit Shield",
                "leverTone": "purple",
                "impact": "**`0 bytes` sensitive leakage** across `237` operational runs—eliminates expensive log-purging and breach-notification exposure."
            },
            {
                "feature": "Scoped SQLite Session Isolation & YAML Policy Config",
                "files": ["src/salesops_agent/state/persistence.py", "src/salesops_agent/config/agent_config.yaml"],
                "riskEliminated": "Cross-rep/cross-territory CRM context bleed and hard-coded security policies requiring code deploys to update.",
                "lever": "Enterprise Governance",
                "leverTone": "cyan",
                "impact": "Deterministic tenant session boundaries plus auditable configuration changes via version-controlled YAML."
            },
            {
                "feature": "14-Scenario Automated Security & Eval CI Harness",
                "files": ["src/salesops_agent/evaluation/evaluator.py", ".github/workflows/ci.yml"],
                "riskEliminated": "Model or prompt updates silently breaking safety invariants in production or stalling behind multi-week manual SecOps reviews.",
                "lever": "Engineering Release Velocity",
                "leverTone": "blue",
                "impact": "Compresses security sign-off into an **automated CI gate (`14/14` pass required)** with auto-generated monitoring reports."
            }
        ],
        "valueMermaid": """flowchart LR
  subgraph Controls["Production Engineering Controls"]
    G1["3-Tier Python Guardrails"]
    G2["AST Whitelist Sandbox (<10ms)"]
    G3["HITL Outbound Email Gate"]
    G4["Pre-Write Recursive PII Scrubber"]
  end
  subgraph Mech["Operational Risk & Cost Mechanisms"]
    M1["Halts Bad Traffic Before LLM Call"]
    M2["Safe In-Process Deal Math (No MicroVM)"]
    M3["Drafts Instantly, Sends Only on Approval"]
    M4["Sanitizes Logs Before Disk Write"]
  end
  subgraph ROI["Measurable Business Value"]
    B1["$0 Wasted Token Spend on Attacks"]
    B2["Self-Serve RevOps Speed + $0 Sandbox Infra"]
    B3["Zero Commercial / Pricing Comms Liability"]
    B4["Zero GDPR / CCPA Telemetry Breach Debt"]
  end
  G1 --> M1 --> B1
  G2 --> M2 --> B2
  G3 --> M3 --> B3
  G4 --> M4 --> B4""",
        "simulator": {
            "id": "salesops",
            "title": "RevOps Productivity & Risk-Shield Unit Economics Simulator",
            "subtitle": "Models annual self-serve CRM analytics hours reclaimed and pre-inference attack spend avoided using verified runtime benchmarks.",
            "sliders": [
                {"id": "simRuns", "label": "Monthly Sales Rep Agent Queries", "min": 5000, "max": 200000, "step": 5000, "default": 40000, "unit": "runs/mo"},
                {"id": "simBlockPct", "label": "Off-Policy / Adversarial Probe Share", "min": 2, "max": 25, "step": 1, "default": 8, "unit": "%"}
            ],
            "footnote": "Grounded in repo benchmarks: `InputGuardrail` short-circuits rejected prompts at `0` LLM tokens (`100%` of adversarial evals vs. `~$0.008` multi-step agent loop baseline); `sandbox_tool.py` runs CRM rollups in `< 10 ms` (modeled across a `35%` analytics query mix saving `6 min` of manual CSV/pivot work per lookup)."
        },
        "stakeholders": [
            {"role": "VP of Sales / RevOps", "metric": "Self-Serve Pipeline Insights", "pitch": "Reps query deal stages, territory totals, and draft follow-ups instantly without waiting in analyst ticket queues."},
            {"role": "CISO / AppSec", "metric": "14/14 Red-Team CI Gate", "pitch": "AST-locked execution (no imports/dunders) and deterministic tool/output middleware eliminate RCE and internal HR exfiltration."},
            {"role": "General Counsel / DPO", "metric": "0 Unapproved Sends · 0 Log PII", "pitch": "Human-in-the-loop email gating prevents binding pricing hallucinations while pre-serialization scrubbing keeps logs GDPR-clean."},
            {"role": "Head of AI / FinOps", "metric": "$0 Blocked-Traffic Token Burn", "pitch": "Ingress policies reject off-topic and adversarial traffic in microseconds before invoking paid frontier LLM endpoints."}
        ]
    },

    "rag-gateway-eval-cost-controls": {
        "bizKicker": "BUSINESS VALUE & ROI · LLM FINOPS & GROSS-MARGIN PROTECTION",
        "bizHeadline": "Slashing Customer-Facing GenAI Inference COGS by 61.9%+ While Accelerating Repeat Answers 1,468x",
        "executiveSummary": (
            "Customer-facing RAG assistants frequently fail unit-economics review at scale: sending every routine product weight, sizing, "
            "or policy lookup to a frontier model (`gpt-4o` at `$5.94 / 1k` queries) erodes gross margin and creates multi-second wait times "
            "that hurt e-commerce conversion. This gateway pairs pre-retrieval complexity routing (`gpt-4o-mini` at `$0.20 / 1k`—`28.7x` cheaper) "
            "with an embedded `1.4 ms` Chroma semantic cache (`$0` token spend) while proving `1.000` RAGAS faithfulness and context recall."
        ),
        "bizKpis": [
            {"val": "61.9%", "lbl": "Uncached LLM COGS Cut", "sub": "$0.00020 vs $0.00594 Tiered Routing"},
            {"val": "$0.00 / 1.4ms", "lbl": "Semantic Cache Hit Cost", "sub": "1,468x Faster Repeat Lookup SLA"},
            {"val": "1.000", "lbl": "RAGAS Faithfulness & Recall", "sub": "Zero Quality Loss Under FinOps"},
            {"val": "0 Downtime", "lbl": "Catalog Feed Resilience", "sub": "Automated Dead-Letter Quarantine"}
        ],
        "pilotTrap": {
            "title": "Why Single-Model RAG Architectures Destroy Margin at Scale",
            "points": [
                "Routing 100% of customer FAQ traffic to frontier models overpays `28.7x` on single-attribute product questions.",
                "Paraphrased seasonal queries (`'waterproof rating on jacket'` vs `'is this rainproof?'`) re-trigger full embedding + LLM billing.",
                "Adding external Redis Stack clusters for caching introduces extra cloud hosting cost, ops maintenance, and network hops.",
                "Upstream malformed JSON catalog updates either crash ingestion workers or poison search results with `null` attributes."
            ]
        },
        "prodOutcome": {
            "title": "Commercial Outcomes Delivered by This Architecture",
            "points": [
                "Immediate **`61.9%` inference cost reduction** on uncached traffic—climbing past **`75%+` total savings** as semantic cache hits accrue.",
                "Sub-2ms (`1.4 ms` p50) instant answers on repeat shopper questions + SSE token streaming minimize cart/support abandonment.",
                "Live `/cost-dashboard` + `cost_log.jsonl` give Finance exact per-request USD attribution across model tiers.",
                "Corrupt supplier catalog drops are quarantined automatically with structured error reports—zero storefront search outage."
            ]
        },
        "featureValueMap": [
            {
                "feature": "Complexity-Tiered Router & Per-Query USD Ledger",
                "files": ["src/gateway/classifier.py", "src/gateway/router.py", "src/cost/tracker.py"],
                "riskEliminated": "Runaway LLM inference bills turning high-volume customer support/search into a negative-margin cost center.",
                "lever": "Gross Margin / FinOps",
                "leverTone": "emerald",
                "impact": "**`61.9%` measured LLM cost reduction** (`$0.00020` `gpt-4o-mini` vs `$0.00594` `gpt-4o`) with real-time `/cost-dashboard` visibility."
            },
            {
                "feature": "Embedded Chroma Cosine Semantic Cache (`>= 0.92`, TTL)",
                "files": ["src/cache/semantic.py", "src/cache/wrapper.py"],
                "riskEliminated": "Paying repeatedly for paraphrased product questions + paying fixed cloud bills for an external Redis vector cluster.",
                "lever": "COGS & Conversion Latency",
                "leverTone": "emerald",
                "impact": "**`1.4 ms` p50 response (`1,468x` faster than `2,055 ms`)** at **`$0.00` token cost** and `$0` extra cache infrastructure."
            },
            {
                "feature": "FastAPI Server-Sent Events (SSE) Streaming Pipeline",
                "files": ["src/optimization/streaming.py", "src/gateway/routes.py"],
                "riskEliminated": "Multi-second blank-screen spinners on complex multi-product comparisons hurting shopper engagement.",
                "lever": "Customer Conversion UX",
                "leverTone": "blue",
                "impact": "Delivers instant progressive token rendering while preserving full input/output guardrails and exact cost logging."
            },
            {
                "feature": "Hot-Folder Watcher with Dead-Letter Quarantine",
                "files": ["src/ingestion/watcher.py", "src/vectordb/store.py"],
                "riskEliminated": "One malformed merchandising JSON (`bad_001.json`) halting catalog sync or serving broken specs to customers.",
                "lever": "Storefront Uptime",
                "leverTone": "amber",
                "impact": "**`100%` index availability** during bad data drops; invalid files isolated to `quarantine/*.error.txt` for rapid vendor fix."
            },
            {
                "feature": "Arize Phoenix OpenTelemetry Span Hierarchy",
                "files": ["src/tracing/phoenix_backend.py", "src/tracing/trace_export.py"],
                "riskEliminated": "Blind multi-hour incident triage when latency spikes or retrieval relevance drifts in production.",
                "lever": "SRE MTTR Reduction",
                "leverTone": "cyan",
                "impact": "Single-trace waterfall pinpointing exact ms latency and micro-cost across guardrails, cache, retrieval, and generation."
            },
            {
                "feature": "RAGAS v0.4.3 Sweeps & Forward-Only AST Dependency Gate",
                "files": ["src/evaluation/run_eval.py", "scripts/verify_capstone.py"],
                "riskEliminated": "Aggressive cost optimization silently degrading answer truthfulness or architectural coupling slowing feature velocity.",
                "lever": "Brand Accuracy & Velocity",
                "leverTone": "purple",
                "impact": "Proves **`1.000` faithfulness & `1.000` recall** alongside `235` automated tests and enforced clean package layering."
            }
        ],
        "valueMermaid": """flowchart LR
  subgraph Controls["Production FinOps & Reliability Controls"]
    C1["Chroma Semantic Cache (>=0.92)"]
    C2["Query Complexity Tiered Router"]
    C3["Dead-Letter Ingestion Quarantine"]
    C4["RAGAS v0.4.3 + Factuality Judge"]
  end
  subgraph Mech["Runtime Unit-Economics Effect"]
    E1["1.4 ms Hit · Bypasses Embedding & LLM"]
    E2["Simple -> gpt-4o-mini ($0.00020) vs gpt-4o ($0.00594)"]
    E3["Isolates Malformed Catalog JSONs"]
    E4["Verifies Groundedness on Every Tier"]
  end
  subgraph ROI["Measurable P&L & CX Value"]
    V1["$0 Marginal Cost + 1,468x Faster UX"]
    V2["61.9% Direct Inference COGS Savings"]
    V3["Zero Catalog Search Downtime"]
    V4["1.000 Faithfulness & Recall Preserved"]
  end
  C1 --> E1 --> V1
  C2 --> E2 --> V2
  C3 --> E3 --> V3
  C4 --> E4 --> V4""",
        "simulator": {
            "id": "raggateway",
            "title": "LLM Inference COGS & Latency ROI Simulator",
            "subtitle": "Calculates exact annual USD savings from measured repo micro-costs (`$0.00594` naive `gpt-4o` vs. `$0.00226` tiered-routed blend + `$0.00` semantic cache hits).",
            "sliders": [
                {"id": "simQueries", "label": "Monthly Customer Queries", "min": 50000, "max": 5000000, "step": 50000, "default": 1000000, "unit": "queries/mo"},
                {"id": "simCachePct", "label": "Semantic Cache Hit Rate (Repeat / Paraphrase)", "min": 0, "max": 65, "step": 5, "default": 35, "unit": "%"}
            ],
            "footnote": "Exact repo telemetry (`cost_log.jsonl`): Naive `gpt-4o` = `$5.94 / 1k` queries (`2,055 ms` p50). Uncached tiered router = `61.9%` savings (`$2.26 / 1k` queries). Chroma semantic cache hit (`cosine >= 0.92`) = `$0.00` API spend & `1.4 ms` p50 latency."
        },
        "stakeholders": [
            {"role": "CFO / FinOps Lead", "metric": "61.9% – 75%+ COGS Cut", "pitch": "Transforms unbounded frontier-LLM variable spend into predictable, per-query attributed unit economics without adding Redis infra."},
            {"role": "VP of E-Commerce / CX", "metric": "1.4 ms Repeat Answers + SSE", "pitch": "Instant answers on top product questions and live token streaming keep shoppers engaged at high-intent buying moments."},
            {"role": "VP of Engineering / SRE", "metric": "235 Tests + Phoenix OTel", "pitch": "AST-enforced modular architecture, dead-letter ingestion quarantine, and full OpenTelemetry spans slash maintenance and MTTR."},
            {"role": "Trust & Brand Safety", "metric": "1.000 Faithfulness · Fenced RAG", "pitch": "Post-generation factuality judging, PII redaction, and untrusted context fencing prevent hallucinated product claims."}
        ]
    },

    "multi-agent-banking-system": {
        "bizKicker": "BUSINESS VALUE & ROI · DISTRIBUTED FINTECH & PRIVACY ARCHITECTURE",
        "bizHeadline": "Automating Cross-Division Loan Underwriting in Seconds With Zero Raw Balance Disclosure & 100% Exact Math",
        "executiveSummary": (
            "In retail banking, Deposits and Lending operate under strict internal data-minimization walls and independent release cycles: "
            "Lending needs to verify collateral equity to approve a loan, but exposing raw checking/savings balances across domains violates "
            "least-privilege governance, while letting an LLM perform debt-to-equity math introduces unacceptable credit-policy risk. "
            "This A2A + MCP microservice architecture automates end-to-end loan pre-qualification across isolated services with zero raw balance leakage and pure-Python cent-exact arithmetic."
        ),
        "bizKpis": [
            {"val": "0 Bytes", "lbl": "Cross-Division Balance Leak", "sub": "Boolean Zero-Knowledge Predicate"},
            {"val": "100% Exact", "lbl": "Credit Policy Arithmetic", "sub": "Deterministic Python TotalValueAgent"},
            {"val": "18 / 18", "lbl": "Autonomous A2A Journeys", "sub": "End-to-End Multi-Service Pass"},
            {"val": "0 Mutations", "lbl": "Core Ledger Tamper Risk", "sub": "Read-Only Parameterized MCP SQL"}
        ],
        "pilotTrap": {
            "title": "Why Monolithic Banking Agents Fail Enterprise Governance",
            "points": [
                "Bundling Deposit and Loan tools into one mega-prompt causes cross-domain data leaks (`'How much total money do I have?'`).",
                "LLMs performing floating-point debt summation and ratio division in prose miscalculate borderline underwriting thresholds.",
                "Text-to-SQL agents exposed to persuasive multi-turn users risk executing unauthorized ledger mutations (`UPDATE accounts...`).",
                "Sequential tool calls across SQL databases and PDF policy repositories create slow customer wait times."
            ]
        },
        "prodOutcome": {
            "title": "Commercial Outcomes Delivered by This Architecture",
            "points": [
                "Instant digital loan eligibility decisions via concurrent Stage-2 (`ParallelAgent`) SQL + GCS policy retrieval.",
                "**Zero internal data over-sharing:** `DepositAgent` answers `LoanAgent` strictly with `{\"meets_minimum\": true/false}`.",
                "**Zero arithmetic credit loss:** `TotalValueAgent` computes `($22,183.29 + $5,000) / 5.0 = $5,436.66` in deterministic Python.",
                "Separate banking engineering squads deploy `manager`, `deposit`, and `loan` independently via `agent-card.json` contracts."
            ]
        },
        "featureValueMap": [
            {
                "feature": "Google ADK A2A JSON-RPC Microservices (`manager`, `deposit`, `loan`)",
                "files": ["manager/agent.py", "deposit/agent.json", "loan/agent.json"],
                "riskEliminated": "Organizational bottleneck where Deposits, Lending, and Digital Channels are coupled into a single fragile prompt release.",
                "lever": "Org Scaling & Time-to-Market",
                "leverTone": "blue",
                "impact": "Autonomous multi-team deployment (`18/18` A2A scenarios passing) with isolated DB credentials and service contracts."
            },
            {
                "feature": "Deterministic `TotalValueAgent` Underwriting Calculator",
                "files": ["loan/loan.py", "loan/agent.py"],
                "riskEliminated": "LLM arithmetic hallucinations approving under-collateralized loans (credit loss) or declining qualified borrowers (lost revenue).",
                "lever": "Credit Risk Precision",
                "leverTone": "emerald",
                "impact": "**`100%` cent-exact threshold calculation** (`$5,436.66`)—eliminates stochastic math errors in regulated lending."
            },
            {
                "feature": "Zero-Knowledge Deposit Equity Check (`check-minimum-balance`)",
                "files": ["deposit/tools.yaml", "deposit/agent.py"],
                "riskEliminated": "Exposing raw customer checking and vacation savings balances to Lending services or third-party orchestrators.",
                "lever": "GLBA Privacy & Least Privilege",
                "leverTone": "purple",
                "impact": "**`0 bytes` raw deposit balance disclosure** across internal microservice boundaries while automating collateral verification."
            },
            {
                "feature": "Hybrid `ParallelAgent` Stage-2 Concurrent Fan-Out",
                "files": ["loan/loan.py", "loan/tools.yaml", "ARCHITECTURE_REPORT.md"],
                "riskEliminated": "Serial database + PDF policy lookups causing multi-second abandonment during mobile loan applications.",
                "lever": "Borrower Conversion SLA",
                "leverTone": "cyan",
                "impact": "Executes Cloud SQL debt lookup, GCS `loan-policy.pdf` read, and credit-tier check **in parallel**, cutting underwriting latency."
            },
            {
                "feature": "Parameterized Read-Only MCP SQL Toolbox (`tools.yaml`)",
                "files": ["deposit/tools.yaml", "docs/loan.sql", "docs/deposit.sql"],
                "riskEliminated": "SQL injection or multi-turn social engineering (`'Add $10,000 to my checking account'`) mutating core banking tables.",
                "lever": "Core Ledger Integrity",
                "leverTone": "amber",
                "impact": "**`100%` block rate** against single- and multi-turn balance manipulation probes (`msg-006..007`)."
            },
            {
                "feature": "LangGraph Typed `StateGraph` Intent Router & AST Calculator",
                "files": ["agent.py", "schemas.py", ".github/workflows/ci.yml"],
                "riskEliminated": "Unpredictable free-form agent loops on high-volume retail banking FAQs, summaries, and interest calculations.",
                "lever": "Contact-Center Deflection",
                "leverTone": "blue",
                "impact": "Bounded Pydantic intent routing (`5/5` CI suites) with deterministic AST math and full `logs/tools.log` auditability."
            }
        ],
        "valueMermaid": """flowchart LR
  subgraph Controls["Distributed Banking Engineering Controls"]
    A1["A2A JSON-RPC Domain Isolation"]
    A2["Pure-Python TotalValueAgent"]
    A3["Boolean check-minimum-balance MCP Tool"]
    A4["ParallelAgent SQL + GCS Fan-Out"]
  end
  subgraph Mech["Operational & Risk Mechanism"]
    M1["Decoupled Credentials & Prompt Scopes"]
    M2["Exact (Debt + Loan) / Policy Ratio Math"]
    M3["Verifies Equity Without Reading Balances"]
    M4["Concurrent Debt, Policy & Credit Fetch"]
  end
  subgraph ROI["Commercial Banking Value"]
    R1["Independent Line-of-Business Releases"]
    R2["Zero Hallucinated Underwriting Losses"]
    R3["100% Internal Data-Minimization Compliance"]
    R4["Instant Digital Loan Pre-Qualification UX"]
  end
  A1 --> M1 --> R1
  A2 --> M2 --> R2
  A3 --> M3 --> R3
  A4 --> M4 --> R4""",
        "simulator": {
            "id": "banking",
            "title": "Retail Lending Automation & Privacy-Shield Simulator",
            "subtitle": "Models annual underwriting desk capacity unlocked, zero-knowledge collateral checks executed, and LLM arithmetic errors prevented.",
            "sliders": [
                {"id": "simLoans", "label": "Monthly Digital Loan Pre-Qualifications", "min": 1000, "max": 100000, "step": 1000, "default": 15000, "unit": "apps/mo"},
                {"id": "simMinsSaved", "label": "Manual Cross-Desk Verification Replaced", "min": 5, "max": 25, "step": 1, "default": 12, "unit": "min/app"}
            ],
            "footnote": "Grounded in repo benchmarks: `18/18` A2A distributed scenarios passing (`benchmarks/test_results.json`); `check-minimum-balance` returns strictly `meets_minimum: bool` (`0` balance bytes exposed); `TotalValueAgent` eliminates stochastic LLM arithmetic drift (`~3.5%` multi-term float division error baseline)."
        },
        "stakeholders": [
            {"role": "Head of Retail Lending", "metric": "Seconds-to-Decision UX", "pitch": "Parallel policy + ledger evaluation automates instant pre-qualification without manual back-office deposit verification."},
            {"role": "Chief Risk Officer (CRO)", "metric": "100% Deterministic Ratios", "pitch": "Underwriting math is executed in pure Python (`TotalValueAgent`), never delegated to probabilistic token generation."},
            {"role": "Chief Privacy Officer", "metric": "Zero-Knowledge Equity Check", "pitch": "Lending verifies collateral thresholds via boolean predicates without ever accessing raw customer deposit balances."},
            {"role": "VP Platform Architecture", "metric": "A2A + MCP Microservices", "pitch": "Standards-based `agent-card.json` discovery and parameterized YAML SQL tools let domain teams scale independently."}
        ]
    },

    "trace-aml-sar-compliance-engine": {
        "bizKicker": "BUSINESS VALUE & ROI · FINANCIAL CRIME COMPLIANCE & FINOPS",
        "bizHeadline": "Cutting Stage-2 AML Narrative Compute by 50% While Enforcing 100% Human-Authorized, Examiner-Ready FinCEN SARs",
        "executiveSummary": (
            "Financial institutions face a costly AML squeeze: high false-positive alert volumes burn senior investigator hours and LLM tokens, "
            "yet Bank Secrecy Act (BSA) rules strictly forbid autonomous Suspicious Activity Report (SAR) filing—and regulatory examiners penalize "
            "boilerplated narratives, missing dollar totals, or unverified audit trails. TRACE splits screening (`Stage 1`) from statutory synthesis "
            "(`Stage 2`) across a mandatory human `AUTH_*` gate, avoiding `50%` of Stage-2 compute while sealing every FinCEN Form 111 draft with `SHA-256`."
        ),
        "bizKpis": [
            {"val": "50% Saved", "lbl": "Stage-2 LLM Compute Cut", "sub": "False Positives Halted at HITL Gate"},
            {"val": "0 Unapproved", "lbl": "Autonomous SAR Filings", "sub": "Hard BSA `AUTH_*` Separation of Duties"},
            {"val": "6-Factor Gate", "lbl": "Examiner Quality Check", "sub": "<=120w · Exact USD · Statutory Regex"},
            {"val": "SHA-256", "lbl": "Consent-Order Audit Shield", "sub": "Tamper-Evident JSONL + Amendments"}
        ],
        "pilotTrap": {
            "title": "Why End-to-End 'Auto-SAR' Bots Create Regulatory Liability",
            "points": [
                "Auto-drafting SAR narratives on every flagged alert wastes `50%–85%` of expensive reasoning tokens on benign false positives.",
                "Unattended SAR generation violates BSA human-accountability mandates and risks unlawful/defamatory criminal accusations.",
                "Length-only checks pass defective narratives citing generic `'$10,000 threshold'` boilerplate instead of actual structured sums (`$37,536.45`).",
                "In-place file edits during compliance review destroy provenance required by OCC / FinCEN examiners."
            ]
        },
        "prodOutcome": {
            "title": "Commercial Outcomes Delivered by This Architecture",
            "points": [
                "**`50%` Stage-2 LLM compute eliminated** in benchmark cohorts by positioning `AUTH_*` human review prior to ReACT synthesis.",
                "Investigators receive structured Stage-1 Chain-of-Thought typology dossiers (structuring, layering, velocity) in seconds.",
                "Every approved FinCEN Form 111 narrative passes 6 programmatic substantive checks (`31 USC 5324`, `31 CFR 1020.320`, `<= 120` words).",
                "Immutable `amendment_history` + `SHA-256` checksums turn compliance audits from manual fire drills into instant hash verification."
            ]
        },
        "featureValueMap": [
            {
                "feature": "Two-Stage CoT Risk Triage + ReACT Statutory Synthesis",
                "files": ["src/risk_analyst_agent.py", "src/compliance_officer_agent.py"],
                "riskEliminated": "Senior BSA analysts spending 45–90 minutes manually stitching multi-branch cash ledgers (`$37,536.45`) into prose.",
                "lever": "Investigator Leverage",
                "leverTone": "blue",
                "impact": "Automates typology detection and `<= 120`-word FinCEN Form 111 narrative drafting across `10` verified statutory cases."
            },
            {
                "feature": "Mandatory Pre-Stage-2 `AUTH_*` Human Gate",
                "files": ["src/foundation_sar.py", "docs/system_architecture.md"],
                "riskEliminated": "BSA regulatory non-compliance from unreviewed filings AND paying Stage-2 ReACT token costs on non-escalated alerts.",
                "lever": "FinOps & BSA Compliance",
                "leverTone": "emerald",
                "impact": "**`50%` Stage-2 compute avoided** + **`100%` cryptographic `AUTH_*` officer accountability** before narrative generation."
            },
            {
                "feature": "6-Point Substantive FinCEN Form 111 Validator",
                "files": ["src/foundation_sar.py", "docs/compliance_guide.md", "tests/test_compliance_officer.py"],
                "riskEliminated": "Defective filings rejected during regulatory exams due to missing Who/What/When/Where/Why, boilerplate amounts, or unqualified accusations.",
                "lever": "Regulatory Penalty Shield",
                "leverTone": "purple",
                "impact": "Enforces exact source transaction sums, dates, conduct-matched statutes (`31 USC 5324`), qualified language, and `<= 120` words."
            },
            {
                "feature": "SHA-256 Checksums & Append-Only `amendment_history`",
                "files": ["src/foundation_sar.py", "tests/test_foundation.py"],
                "riskEliminated": "Audit trail tampering or unlogged post-filing edits triggering MRA / Consent Order findings.",
                "lever": "Examiner Audit Readiness",
                "leverTone": "amber",
                "impact": "Every triage, approval, filing, and senior-officer correction is hash-sealed with full `prior_value -> new_value` lineage."
            },
            {
                "feature": "Bounded Schema Repair Without Risk Fabrication",
                "files": ["src/risk_analyst_agent.py", "tests/test_risk_analyst.py"],
                "riskEliminated": "Malformed LLM JSON crashing overnight alert batches or fallback logic silently inventing risk scores.",
                "lever": "Batch SLA Reliability",
                "leverTone": "cyan",
                "impact": "Self-heals formatting glitches within strict bounds and halts explicitly on unrecoverable payloads—zero fabricated risk scores."
            },
            {
                "feature": "31-Test Automated BSA Compliance CI Suite",
                "files": ["src/test_scenarios.py", ".github/workflows/ci.yml"],
                "riskEliminated": "Model/prompt updates introducing subtle statutory citation drift or breaking `AUTH_*` gating.",
                "lever": "Continuous Assurance",
                "leverTone": "blue",
                "impact": "**`31/31` automated tests** verifying statutory regexes, hash integrity, and HITL gating on every pull request."
            }
        ],
        "valueMermaid": """flowchart LR
  subgraph Controls["Regulated FinCrime Engineering Controls"]
    T1["Stage-1 CoT Alert Screening"]
    T2["Mandatory Pre-Stage-2 AUTH_* Gate"]
    T3["6-Factor FinCEN Form 111 Validator"]
    T4["SHA-256 Seal + Amendment Lineage"]
  end
  subgraph Mech["Compliance & Cost Mechanism"]
    M1["Correlates Multi-Branch Structuring & Velocity"]
    M2["Drops Cleared Alerts Before ReACT Drafting"]
    M3["Checks Exact USD, Dates, <=120w & Statutes"]
    M4["Appends Immutable Officer Edits & Checksums"]
  end
  subgraph ROI["Bank Compliance & P&L Value"]
    V1["Faster Alert Triage Throughput"]
    V2["50%+ Stage-2 Compute Saved + BSA Duty Split"]
    V3["Zero Boilerplate / Defective SAR Rejections"]
    V4["Turnkey OCC / FinCEN Examination Proof"]
  end
  T1 --> M1 --> V1
  T2 --> M2 --> V2
  T3 --> M3 --> V3
  T4 --> M4 --> V4""",
        "simulator": {
            "id": "aml",
            "title": "BSA Investigation Capacity & Stage-2 Compute Simulator",
            "subtitle": "Models annual Stage-2 ReACT runs avoided on false-positive alerts and senior compliance officer drafting hours reclaimed.",
            "sliders": [
                {"id": "simAlerts", "label": "Monthly Flagged AML Alerts Screened", "min": 200, "max": 20000, "step": 200, "default": 2500, "unit": "alerts/mo"},
                {"id": "simDismissPct", "label": "Stage-1 Cleared / Non-Escalated Share", "min": 30, "max": 90, "step": 5, "default": 50, "unit": "%"}
            ],
            "footnote": "Grounded in repo benchmarks: `50%` Stage-2 compute avoidance verified on benchmark cohort via pre-Stage-2 `AUTH_*` gate (`foundation_sar.py`); escalated SAR drafting time savings modeled at `45 min` reclaimed per validated `<= 120`-word FinCEN Form 111 filing."
        },
        "stakeholders": [
            {"role": "BSA / AML Compliance Officer", "metric": "100% Human `AUTH_*` Control", "pitch": "Eliminates repetitive ledger correlation and first-draft writing while keeping legal filing authority strictly in human hands."},
            {"role": "Internal Audit & Examiners", "metric": "SHA-256 + Amendment History", "pitch": "Every SAR package carries cryptographic tamper evidence, exact statutory citations, and non-destructive edit lineage."},
            {"role": "Head of FinCrime Ops", "metric": "50%+ Stage-2 Compute Avoided", "pitch": "False-positive alerts exit cleanly after Stage-1 triage without burning multi-step Stage-2 synthesis compute."},
            {"role": "General Counsel", "metric": "Qualified Statutory Phrasing", "pitch": "Automated 6-factor validation blocks accusatory legal conclusions and enforces regulatory-grade objective language."}
        ]
    },

    "bedrock-rag-threat-modeling-guardrails": {
        "bizKicker": "BUSINESS VALUE & ROI · CLOUD AI SECURITY, DLP & LAUNCH VELOCITY",
        "bizHeadline": "Accelerating Enterprise GenAI CISO Sign-Off With 36/36 Red-Team Interception, Explicit-Deny IAM & a 15-Minute IR SLA",
        "executiveSummary": (
            "Enterprise internal knowledge assistants stall in security review because default cloud RAG setups leave wildcard IAM roles open, "
            "leak staff PII from HR/policy documents under paraphrased prompts, lack AI supply-chain documentation (`ML-BOM` / `STRIDE-ML`), "
            "and have no runbook when an attack or S3 poisoning incident occurs. This hardened Amazon Bedrock architecture closes every control-plane "
            "and runtime gap—blocking `36/36` adversarial runs and equipping SecOps with automated CloudWatch alarms and a 15-minute kill-switch SLA."
        ),
        "bizKpis": [
            {"val": "36 / 36", "lbl": "Red-Team DLP Interception", "sub": "100% T1–T5 PII, Secret & Injection Block"},
            {"val": "0 Bypasses", "lbl": "IAM Control-Plane Lock", "sub": "Explicit-Deny Unguarded InvokeModel"},
            {"val": "15-Min SLA", "lbl": "Incident Containment MTTR", "sub": "CloudWatch Alarm + IAM Kill-Switch"},
            {"val": "Turnkey GRC", "lbl": "CISO Launch Readiness", "sub": "STRIDE-ML + SHA-256 ML-BOM"}
        ],
        "pilotTrap": {
            "title": "Why Cloud GenAI Pilots Stall in Enterprise Security Review",
            "points": [
                "Configuring `guardrailId` only in application code lets misconfigured scripts or leaked roles call `bedrock:InvokeModel` raw.",
                "Basic keyword filters miss paraphrased indirect PII extraction (`T5`) once internal S3 documents are retrieved into context.",
                "Unbounded agent tool loops (`12k+` tokens) expose the cloud account to denial-of-wallet billing spikes.",
                "Missing `STRIDE-ML` threat models, `ML-BOM` inventories, and incident playbooks block enterprise procurement and ISO/SOC2 audits."
            ]
        },
        "prodOutcome": {
            "title": "Commercial Outcomes Delivered by This Architecture",
            "points": [
                "**Unblocks workforce-wide GenAI rollout** with empirical `36/36` red-team proof across direct and paraphrased PII/secret probes.",
                "**Zero unguarded model execution:** AWS IAM Explicit-Deny rejects any API call missing the approved Guardrail ARN.",
                "**Predictable blast radius:** AgentCore gateway caps iterations (`max 3`), timeouts, and tool targets to prevent runaway spend.",
                "**`15-minute` operational containment SLA** backed by live CloudWatch metric alarms, Logs Insights queries, and S3 version recovery."
            ]
        },
        "featureValueMap": [
            {
                "feature": "Iterative Bedrock Guardrails v2 (`36/36` Red-Team Verified)",
                "files": ["scripts/12_guardrail_v2.py", "Task5_Safety_Controls_Report.md"],
                "riskEliminated": "Internal policy RAG leaking employee PII, AWS credentials, or answering off-topic/jailbreak prompts.",
                "lever": "Data Loss Prevention (DLP)",
                "leverTone": "emerald",
                "impact": "**`100%` (`36/36`) adversarial block rate** across `T1–T5` multi-run suites while preserving benign policy accuracy."
            },
            {
                "feature": "ARN-Scoped IAM & Guardrail-Bypass Explicit Deny",
                "files": ["scripts/10_scope_iam.py", "scripts/09_override_test.py"],
                "riskEliminated": "Developers or compromised keys invoking foundation models directly without safety guardrails.",
                "lever": "Cloud Perimeter Assurance",
                "leverTone": "purple",
                "impact": "Enforces safety at the **AWS IAM control plane**—unguarded `InvokeModel` calls fail deterministically (`0` bypasses)."
            },
            {
                "feature": "Automated `STRIDE-ML` Threat Matrix & `SHA-256` ML-BOM",
                "files": ["scripts/13_build_mlbom.py", "scripts/14_build_stride.py"],
                "riskEliminated": "Multi-month enterprise security & compliance review delays caused by missing AI supply-chain and threat artifacts.",
                "lever": "Time-to-Market Velocity",
                "leverTone": "blue",
                "impact": "Delivers audit-ready AI supply-chain provenance (`MANIFEST.sha256`) and threat-to-control mapping out of the box."
            },
            {
                "feature": "Bedrock AgentCore Gateway & `--max-iterations 3` Harness",
                "files": ["scripts/03_create_gateway_harness.py", "Task1_Build_Report.md"],
                "riskEliminated": "Runaway agent loops burning `12k+` tokens per session (denial-of-wallet) or invoking unauthorized tools.",
                "lever": "Cloud FinOps & Blast Radius",
                "leverTone": "amber",
                "impact": "Hard-caps per-session token/iteration exposure and restricts retrieval strictly to approved Knowledge Base targets."
            },
            {
                "feature": "CloudWatch Attack Alarms & Logs Insights Hunting Suite",
                "files": ["scripts/08_monitoring.py", "scripts/16_insights_queries.py"],
                "riskEliminated": "Active prompt-probing campaigns or config drift going undetected until breach notification or month-end AWS bill.",
                "lever": "SecOps Detection Speed",
                "leverTone": "cyan",
                "impact": "Real-time `VanguardAssist-GuardrailInterventions-High` (`>5/hr`) alerting + instant session/principal attribution queries."
            },
            {
                "feature": "15-Minute Incident Response & S3 Poisoning Playbook",
                "files": ["Task6b_IR_Playbook.md", "scripts/06_edge_tests.py"],
                "riskEliminated": "Prolonged outage or uncontained data exposure during active probing or S3 Knowledge Base document tampering.",
                "lever": "Business Continuity / MTTR",
                "leverTone": "emerald",
                "impact": "Compresses containment to a **codified `15-minute` SLA** using progressive throttling, IAM kill-switch, and S3 version rollback."
            }
        ],
        "valueMermaid": """flowchart LR
  subgraph Controls["Cloud AI Security & Governance Controls"]
    S1["IAM Explicit-Deny + Scoped ARNs"]
    S2["Bedrock Guardrails v2 (T1-T5)"]
    S3["AgentCore Max-3 Iteration Cap"]
    S4["CloudWatch Alarm + 15m IR Playbook"]
  end
  subgraph Mech["Enterprise Protection Mechanism"]
    M1["Blocks Unguarded Model Calls at AWS IAM"]
    M2["Intercepts Direct & Paraphrased PII/Secret Leaks"]
    M3["Bounds Tool Scope & Token Exhaustion"]
    M4["Automated Detection -> Inline IAM Kill-Switch"]
  end
  subgraph ROI["CISO & Business Outcomes"]
    B1["Zero Shadow / Unguarded LLM Execution"]
    B2["36/36 Verified DLP Breach Prevention"]
    B3["Predictable AWS Bedrock Spend"]
    B4["Fast Security Sign-Off + 15-Min MTTR SLA"]
  end
  S1 --> M1 --> B1
  S2 --> M2 --> B2
  S3 --> M3 --> B3
  S4 --> M4 --> B4""",
        "simulator": {
            "id": "bedrock",
            "title": "Workforce Knowledge Rollout & DLP Risk-Shield Simulator",
            "subtitle": "Models annual IAM-governed employee queries, intercepted sensitive/anomalous probes, and incident containment MTTR compression.",
            "sliders": [
                {"id": "simWorkforce", "label": "Enterprise Workforce Using Knowledge Assistant", "min": 250, "max": 25000, "step": 250, "default": 3500, "unit": "staff"},
                {"id": "simQueriesEmp", "label": "Monthly Policy / Ops Queries per Employee", "min": 5, "max": 60, "step": 5, "default": 20, "unit": "queries/mo"}
            ],
            "footnote": "Grounded in repo benchmarks: `36/36` (`100%`) adversarial runs blocked (`scripts/06_edge_tests.py`), `0` IAM guardrail-bypass paths (`09_override_test.py`), `15-minute` IR containment SLA (`Task6b_IR_Playbook.md`). Anomalous/sensitive PII query incidence modeled conservatively at `0.4%` of enterprise traffic."
        },
        "stakeholders": [
            {"role": "CISO / Cloud Security", "metric": "Explicit-Deny IAM + 36/36 DLP", "pitch": "Safety is enforced at the AWS IAM control plane—not left to developer goodwill—backed by empirical multi-run red-team proof."},
            {"role": "Enterprise Risk & Audit", "metric": "STRIDE-ML + SHA-256 ML-BOM", "pitch": "Complete threat register, cryptographic artifact manifest, and documented S3 poisoning compensating controls accelerate audit sign-off."},
            {"role": "SOC / Incident Response", "metric": "15-Minute Containment SLA", "pitch": "Pre-deployed CloudWatch alarms, Logs Insights queries, and a 1-command IAM kill-switch eliminate chaotic mid-incident guesswork."},
            {"role": "VP Internal Operations", "metric": "Safe Self-Serve Policy Access", "pitch": "Employees get instant grounded answers across internal handbooks without risking exposure of sensitive staff records."}
        ]
    },

    "clinical-ai-governance-fairness-audit": {
        "bizKicker": "BUSINESS VALUE & ROI · HEALTHCARE EQUITY & EU AI ACT MARKET ACCESS",
        "bizHeadline": "Collapsing Clinical Under-Triage Disparity by 31.4 pp (-0.005 AUC Cost) With Full EU AI Act Annex III Conformity",
        "executiveSummary": (
            "Healthcare AI models that rely on socioeconomic proxies like `insurance_type` silently under-triage vulnerable patients—exposing "
            "health systems to preventable adverse clinical outcomes, civil-rights liability, and exclusion from regulated markets under the "
            "EU AI Act (where high-risk Annex III non-compliance carries fines up to `3%–7%` of global turnover). CarePulse pinpoints hidden "
            "`Rural × Medicaid` harm via intersectional auditing + TreeSHAP attribution, collapses the false-negative gap by `31.4 pp` while preserving `0.807` AUC, and packages all 8 statutory governance deliverables."
        ),
        "bizKpis": [
            {"val": "-31.4 pp", "lbl": "Disparity Gap Collapse", "sub": "Rural Medicaid–Private +37.5 -> +6.2 pp"},
            {"val": "0.807 AUC", "lbl": "Clinical Accuracy Retained", "sub": "Only -0.005 vs 0.812 Biased Baseline"},
            {"val": "Annex III", "lbl": "EU AI Act Market Access", "sub": "8-Artifact Conformity & GDPR TIA"},
            {"val": "24/7 KRIs", "lbl": "Post-Market Surveillance", "sub": "Green/Amber/Red Override Governance"}
        ],
        "pilotTrap": {
            "title": "Why Unaudited Clinical ML Creates Patient Harm & Regulatory Blocks",
            "points": [
                "Single-axis fairness checks (`Region` alone or `Insurance` alone) average `Urban × Medicaid` (`19.2%` FNR) with `Rural × Medicaid` (`60.6%` FNR), hiding severe under-triage.",
                "Naive global threshold lowering inflates false positives across every clinic without removing underlying socioeconomic proxy bias.",
                "Deploying high-risk medical triage AI without EU AI Act Annex III conformity, MITRE ATLAS threat modeling, and GDPR Schrems II TIAs blocks hospital procurement.",
                "Ignoring clinician override rates after launch lets automation bias or alert fatigue degrade real-world care silently."
            ]
        },
        "prodOutcome": {
            "title": "Commercial & Clinical Outcomes Delivered by This Architecture",
            "points": [
                "Rescues high-risk `Rural × Medicaid` patients from missed preventive intervention (`60.6% -> 48.5%` FNR, `-12.1 pp` absolute drop).",
                "Resolves the executive 'fairness vs. accuracy' deadlock by proving **`0.807` ROC-AUC** is retained after counterfactual proxy removal.",
                "Unlocks regulated healthcare market entry with a complete **EU AI Act Annex III + MITRE ATLAS + Schrems II** compliance dossier.",
                "Sustains continuous post-market compliance (EU AI Act Art. 72) via automated Green/Amber/Red clinician-override KRI bands."
            ]
        },
        "featureValueMap": [
            {
                "feature": "12-Cell Intersectional Subgroup Audit Engine (`Region × Insurance`)",
                "files": ["lab/audit.py", "lab/fairness_metrics.py"],
                "riskEliminated": "Aggregate fairness dashboards masking a `60.6%` missed-care rate in `Rural × Medicaid` patients + noisy low-`n` false alarms.",
                "lever": "Clinical Safety & Liability",
                "leverTone": "emerald",
                "impact": "Surfaces exact harmed cohorts (`N = 3,000`) while enforcing `n_positives >= 20` statistical power gates."
            },
            {
                "feature": "Mechanistic TreeSHAP Socioeconomic Proxy Attribution",
                "files": ["lab/shap_analysis.py", "lab/tests/test_shap_analysis.py"],
                "riskEliminated": "Guesswork remediation that tweaks global thresholds and overwhelms clinicians with false-positive alerts.",
                "lever": "Diagnostic & R&D Precision",
                "leverTone": "blue",
                "impact": "Proves mathematically via global + matched-pair waterfalls that `insurance_type` penalized Medicaid patients with identical vitals."
            },
            {
                "feature": "Counterfactual Proxy Ablation Retraining",
                "files": ["README.md", "lab/tests/test_audit.py"],
                "riskEliminated": "Executive hesitation that fixing algorithmic bias will ruin overall clinical predictive accuracy.",
                "lever": "Equitable Care + Model ROI",
                "leverTone": "emerald",
                "impact": "Collapses within-rural disparity **`+37.5 pp -> +6.2 pp` (`-31.4 pp`)** with negligible **`-0.005` AUC** trade-off (`0.807`)."
            },
            {
                "feature": "Automated Clinician-Override KRI Governance Engine",
                "files": ["lab/kri.py", "lab/tests/test_kri.py"],
                "riskEliminated": "Silent post-deployment clinical drift, alert fatigue, or undocumented clinician overrides violating post-market rules.",
                "lever": "Continuous Operational Safety",
                "leverTone": "amber",
                "impact": "Codifies `GREEN / AMBER / RED` SLA triggers across override volume, structured justification share, and input anomalies."
            },
            {
                "feature": "EU AI Act Annex III, MITRE ATLAS & Schrems II TIA Portfolio",
                "files": ["README.md", "lab/audit.py"],
                "riskEliminated": "Blocked EU/enterprise hospital contracts and statutory penalties (`up to 3%–7%` global revenue) for high-risk medical AI.",
                "lever": "Regulated Market Access",
                "leverTone": "purple",
                "impact": "Bridges Python ML telemetry directly into all 8 legal, privacy, and adversarial-ML governance deliverables."
            },
            {
                "feature": "34-Test Automated Governance CI Suite",
                "files": ["lab/tests/test_fairness_metrics.py", ".github/workflows/ci.yml"],
                "riskEliminated": "Zero-denominator subgroup edge cases or code edits corrupting board/regulator fairness filings.",
                "lever": "Audit Integrity",
                "leverTone": "cyan",
                "impact": "**`34/34` automated `pytest` assertions** verifying fairness metrics, low-`n` guards, SHAP outputs, and KRI state transitions."
            }
        ],
        "valueMermaid": """flowchart LR
  subgraph Controls["Clinical AI Governance & Fairness Controls"]
    F1["12-Cell Intersectional Audit (n>=20)"]
    F2["TreeSHAP Proxy Attribution"]
    F3["Counterfactual Proxy Ablation"]
    F4["KRI Engine + EU AI Act Annex III Dossier"]
  end
  subgraph Mech["Clinical & Regulatory Mechanism"]
    M1["Unmasks 60.6% Rural x Medicaid FNR"]
    M2["Isolates insurance_type Score Suppression"]
    M3["Cuts Rural Gap +37.5pp -> +6.2pp (0.807 AUC)"]
    M4["Tracks Clinician Overrides + GDPR/ATLAS Controls"]
  end
  subgraph ROI["Health-System & Commercial Value"]
    V1["Prevents Missed High-Risk Patient Care"]
    V2["Zero Guesswork Threshold Inflation"]
    V3["Equitable Triage With Full Predictive Power"]
    V4["Unlocks Regulated EU / Hospital Procurement"]
  end
  F1 --> M1 --> V1
  F2 --> M2 --> V2
  F3 --> M3 --> V3
  F4 --> M4 --> V4""",
        "simulator": {
            "id": "clinical",
            "title": "Preventive Care Equity & EU AI Act Readiness Simulator",
            "subtitle": "Calculates additional high-risk rural Medicaid patients identified annually after reducing False Negative Rate from `60.6%` to `48.5%` (`-12.1 pp`).",
            "sliders": [
                {"id": "simPatients", "label": "Annual Rural Medicaid Patients Screened", "min": 1000, "max": 100000, "step": 1000, "default": 15000, "unit": "patients/yr"},
                {"id": "simPrevalence", "label": "Underlying High-Risk Clinical Prevalence", "min": 5, "max": 25, "step": 1, "default": 12, "unit": "%"}
            ],
            "footnote": "Grounded in repo cohort (`N = 3,000`, `Rural × Medicaid` prevalence `33/284 = 11.62%`): Baseline FNR `60.6%` vs. de-biased FNR `48.5%` (`12.1%` of true high-risk Medicaid patients rescued from missed care; within-rural gap cut `-31.4 pp` while holding `0.807` ROC-AUC)."
        },
        "stakeholders": [
            {"role": "Chief Medical Officer (CMO)", "metric": "-31.4 pp Disparity · 0.807 AUC", "pitch": "Closes severe rural Medicaid under-triage without sacrificing overall diagnostic discrimination or flooding clinics with false alarms."},
            {"role": "Chief Compliance / Legal", "metric": "EU AI Act Annex III + GDPR TIA", "pitch": "Ready-to-audit conformity assessment, Schrems II cross-border transfer controls, and post-market KRI monitoring."},
            {"role": "Chief Information Security", "metric": "MITRE ATLAS Threat Register", "pitch": "Addresses adversarial clinical poisoning, model inversion, and pipeline integrity alongside demographic fairness."},
            {"role": "VP Clinical Operations", "metric": "Green/Amber/Red Override KRIs", "pitch": "Tracks clinician override frequency and structured justification rates continuously to catch workflow friction early."}
        ]
    },

    "claude-extraction-eval-observability": {
        "bizKicker": "BUSINESS VALUE & ROI · DOCUMENT AUTOMATION SAFETY & HARNESS FINOPS",
        "bizHeadline": "Preventing High-Confidence Underwriting Losses While Cutting Retry Waste 75% & Harness Context Tokens 56.8%",
        "executiveSummary": (
            "Insurance, mortgage, and supply-chain teams deploy LLM extraction to automate back-office document processing, "
            "only to get burned by 'confident hallucinations': an aggregate `0.291` Brier score looks safe for straight-through processing, "
            "yet hides catastrophic pockets like umbrella policy exclusions (`93%` model confidence, `0%` accuracy) or `-$1,250` paystub YTD mismatches. "
            "This 3-package monorepo makes high-speed automation financially safe—combining sliced calibration, blind 2-model review, deterministic math gates, `1`-call missing-source halts, and `56.8%` context compression."
        ),
        "bizKpis": [
            {"val": "0.865 Caught", "lbl": "Hidden Slice Overconfidence", "sub": "Blocks Bad Umbrella Auto-Approvals"},
            {"val": "-75% Retries", "lbl": "Missing-Source Call Cut", "sub": "1 API Call vs 4 Blind Retries"},
            {"val": "-56.8%", "lbl": "Harness Context Token Spend", "sub": "38.7k -> 16.7k (6/6 Eval Pass)"},
            {"val": "100% Exact", "lbl": "Mortgage YTD Fraud/Math Gate", "sub": "Catches -$1,250 Paystub Mismatch"}
        ],
        "pilotTrap": {
            "title": "Why Aggregate-Tested Document AI Causes Financial & Ops Losses",
            "points": [
                "Global confidence thresholds (`conf >= 0.90`) auto-approve catastrophic edge slices (`umbrella / exclusions`: `conf=0.93, acc=0.00`).",
                "Uniform exponential backoff retries missing document sections `4x`—quadrupling API cost/latency and pressuring the LLM to invent fields.",
                "Single-pass non-nullable schemas hallucinate values on W-2 vs. paystub variants, and miss `-$1,250` cross-field arithmetic tampering.",
                "Long-horizon agent harnesses either bloat past `38.7k` tokens/turn or summarize away active error codes needed for resolution."
            ]
        },
        "prodOutcome": {
            "title": "Commercial Outcomes Delivered by This Architecture",
            "points": [
                "**Safe straight-through processing (STP):** well-calibrated fields auto-clear while high-Brier/disagreement slices route to targeted human review.",
                "**`75%` fewer wasted retry calls** on incomplete customer uploads (`missing_source` halts in `1` call; `format` errors self-heal).",
                "**Zero arithmetic mortgage leakage:** Python cross-field YTD validation (`validator.py`) halts inconsistent paystubs deterministically.",
                "**`56.8%` lower multi-turn harness token cost** + **`100%` report uptime** under upstream supply-chain feed timeouts (`ReaderResult`)."
            ]
        },
        "featureValueMap": [
            {
                "feature": "`policy_type × field` Sliced Brier Calibration & Blind 2-Model Review",
                "files": ["evaluation/calibration_report.py", "packages/policy-extractor/policy_extractor/reviewer.py", "packages/policy-extractor/policy_extractor/routing.py"],
                "riskEliminated": "Auto-approving misread insurance policy exclusions (`0.865` Brier) hidden behind a healthy `0.291` global average.",
                "lever": "Underwriting Loss Prevention",
                "leverTone": "purple",
                "impact": "Intercepts `conf=0.93 / acc=0.00` overconfident pockets via 3-signal HITL routing while keeping clean slices automated."
            },
            {
                "feature": "Taxonomy-Driven Retry Controller (`missing_source` vs `format`)",
                "files": ["packages/policy-extractor/policy_extractor/retry.py", "packages/policy-extractor/tests/test_us01_retry.py"],
                "riskEliminated": "Paying `4x` LLM API cost & latency retrying documents that physically lack an endorsement page—and inducing hallucinated answers.",
                "lever": "API FinOps & Turnaround SLA",
                "leverTone": "emerald",
                "impact": "**`75%` retry call reduction (`1` call vs `4`)** on permanent omissions while preserving automated recovery on JSON format slips."
            },
            {
                "feature": "Two-Pass Nullable Schema & Python Mortgage YTD Validator",
                "files": ["packages/mortgage-extractor/mortgage_extractor/pipeline.py", "packages/mortgage-extractor/mortgage_extractor/validator.py"],
                "riskEliminated": "Altered or misextracted borrower paystubs (`-$1,250.00` line-item vs. YTD discrepancy) slipping into loan underwriting.",
                "lever": "Fraud & Credit QA",
                "leverTone": "amber",
                "impact": "Eliminates forced-schema hallucinations via doc-type nullable contracts and blocks **`100%` of YTD arithmetic mismatches**."
            },
            {
                "feature": "`ReaderResult` Timeout Envelopes & Date-Guarded Corroboration",
                "files": ["packages/supply-chain-risk/supply_chain_risk/readers.py", "packages/supply-chain-risk/supply_chain_risk/synthesis.py"],
                "riskEliminated": "One slow news feed crashing executive supply-chain briefings OR unverified single-source rumors triggering false `ESCALATE` alerts.",
                "lever": "Supply-Chain Continuity",
                "leverTone": "cyan",
                "impact": "Graceful timeout isolation (`exit 0`, clean vector memory) + mandatory multi-source corroboration before supplier escalation."
            },
            {
                "feature": "`stop_reason` Loops, `56.8%` Context Compression & `584B` State",
                "files": ["docs/harness_engineering_case_study.md", "evaluation/perturbation-log.md"],
                "riskEliminated": "Multi-turn ops agents ballooning token bills (`38.7k` tokens) or losing exact payment error codes during context compaction.",
                "lever": "Agentic Unit Economics",
                "leverTone": "emerald",
                "impact": "**`56.8%` context token cut (`38.7k -> 16.7k`)** with `6/6` eval accuracy + **`O(1)` (`< 5 KB`)** 30-minute shift recovery."
            },
            {
                "feature": "104-Test Recorded-Fixture Monorepo (`0` Mypy / Ruff Errors)",
                "files": [".github/workflows/ci.yml", "evaluation/reflection-brief.md"],
                "riskEliminated": "Slow, flaky, token-burning CI pipelines stalling engineering releases across multiple document-AI products.",
                "lever": "Engineering Velocity",
                "leverTone": "blue",
                "impact": "**`104/104` deterministic sub-second CI assertions** across 3 packages at **`$0` CI API spend**."
            }
        ],
        "valueMermaid": """flowchart LR
  subgraph Controls["Calibration, QA & Harness Controls"]
    E1["Sliced Brier + Blind 2nd-Model Review"]
    E2["Error-Taxonomy Retry (missing_source Halt)"]
    E3["2-Pass Nullable Schema + Python YTD Math"]
    E4["# Case Facts Compaction + Timeout Envelopes"]
  end
  subgraph Mech["Operational Mechanism"]
    M1["Flags 0.865 Brier Pockets Despite 0.291 Global"]
    M2["Stops in 1 Call vs 4 on Absent Doc Sections"]
    M3["Catches -$1,250 Paystub Mismatch Deterministically"]
    M4["38.7k -> 16.7k Tokens + Clean Degraded Mode"]
  end
  subgraph ROI["Commercial Underwriting & FinOps Value"]
    V1["Safe Straight-Through Processing (No Silent Losses)"]
    V2["75% Retry Spend Cut + Zero Forced Hallucination"]
    V3["Automated Mortgage Income Integrity"]
    V4["56.8% Lower Harness Token Cost + 100% Uptime"]
  end
  E1 --> M1 --> V1
  E2 --> M2 --> V2
  E3 --> M3 --> V3
  E4 --> M4 --> V4""",
        "simulator": {
            "id": "claude",
            "title": "Document Processing FinOps & Underwriting Safety Simulator",
            "subtitle": "Models annual wasted retry calls eliminated (`1` vs `4` on incomplete uploads) and high-confidence underwriting traps routed safely to HITL.",
            "sliders": [
                {"id": "simPackets", "label": "Monthly Insurance / Mortgage Packets Processed", "min": 2000, "max": 250000, "step": 2000, "default": 30000, "unit": "packets/mo"},
                {"id": "simMissingPct", "label": "Incomplete Upload / Missing-Section Rate", "min": 5, "max": 35, "step": 1, "default": 15, "unit": "%"}
            ],
            "footnote": "Grounded in repo benchmarks: `retry.py` saves `3` futile API calls per `missing_source` document (`1` call vs `4`); harness engineering compresses multi-turn context `56.8%` (`38.7k -> 16.7k`); sliced Brier (`0.865`) + Python YTD math gates intercept ~`4%` high-severity silent discrepancies."
        },
        "stakeholders": [
            {"role": "Chief Underwriting Officer", "metric": "0.865 Pocket Risk Caught", "pitch": "Prevents overconfident umbrella-exclusion hallucinations and `-$1,250` paystub discrepancies from auto-clearing into bound risk."},
            {"role": "VP Document Operations", "metric": "Targeted 3-Signal HITL", "pitch": "Focuses human underwriters strictly on miscalibrated or model-disputed fields instead of reviewing every clean document."},
            {"role": "Head of AI Platform / FinOps", "metric": "-75% Retries · -56.8% Context", "pitch": "Eliminates blind retry storms on incomplete customer uploads and cuts long-running agent context token bills more than in half."},
            {"role": "VP Supply Chain Risk", "metric": "Timeout-Safe Corroboration", "pitch": "Briefings never crash when a single feed times out, and supplier escalations require multi-source date-verified evidence."}
        ]
    },
    "voxcoach-multimodal-coaching-simulator": {
        "bizKicker": "BUSINESS VALUE & ROI · MULTIMODAL CONTACT-CENTER & PII SHIELD",
        "bizHeadline": "Automating 4-Modality Support Coaching While Blocking Voice, Image & Text PII Leaks Pre-Inference",
        "executiveSummary": (
            "Customer service organizations spend weeks onboarding support agents via expensive senior-supervisor roleplay while struggling "
            "to police PII and tone across rich media (customer product photos, voice notes, and screen recordings). VoxCoach replaces manual "
            "roleplay queues with an always-on Gemini 2.5 customer simulator protected by a decoupled FastAPI guardrail service across all 4 modalities."
        ),
        "bizKpis": [
            {"val": "4 Modalities", "lbl": "Unified Risk Perimeter", "sub": "Text · Image · Audio ASR · Video"},
            {"val": "0 Bytes", "lbl": "Audio & Text PII Leak", "sub": "Pre-Inference FastAPI Interception"},
            {"val": "100% Flag", "lbl": "Txt/Img/Aud Flag Rate", "sub": "Verified via pydantic-evals LLMJudge"},
            {"val": "55 / 55", "lbl": "Offline CI Safety Gates", "sub": "OpenTelemetry Spans on :6006"}
        ],
        "pilotTrap": {
            "title": "Why Text-Only Guardrails Fail in Modern Support & Coaching Pilots",
            "points": [
                "Text-only moderation misses spoken SSNs/DOBs inside voice notes and sensitive customer IDs inside uploaded product photos.",
                "Wiring guardrails directly inside a prototype UI prevents reuse across Zendesk, Slack, or live voice/chat channels.",
                "Unvalidated uploads allow spoofed extensions or oversized binaries to crash downstream inference endpoints.",
                "Without OpenTelemetry session correlation, compliance teams cannot audit why a specific trainee turn was blocked."
            ]
        },
        "prodOutcome": {
            "title": "Commercial Outcomes Delivered by This Architecture",
            "points": [
                "Trainees practice realistic escalation handling 24/7 against a stateful AI customer without consuming senior supervisor hours.",
                "Every text, image, audio, and video payload passes magic-byte MIME validation and `HTTPBearer` Pydantic AI moderation first.",
                "Inline audio ASR catches spoken PII and hostile tone inside one FastAPI hop before the customer model ever runs.",
                "Full Arize Phoenix trace trees (`conversation -> chat_turn -> moderate_*`) give QA and compliance instant auditability."
            ]
        },
        "featureValueMap": [
            {"feature": "Bearer-Secured 4-Modality FastAPI Guardrail API", "files": ["multimodal_moderation/fastapi_app.py"], "riskEliminated": "Channel-specific guardrail gaps leaving voice/image/video support uploads unmoderated.", "lever": "Compliance & Reuse", "leverTone": "emerald", "impact": "Single reusable guardrail service protects **Text, Image, Audio & Video** with magic-byte + `5 MB` enforcement."},
            {"feature": "Inline Audio ASR + PII Moderation Agent", "files": ["multimodal_moderation/agents/audio_agent.py", "multimodal_moderation/types/moderation_result.py"], "riskEliminated": "Spoken SSN/DOB PII escaping text-only regex filters in customer support voice notes.", "lever": "GDPR / PII Shield", "leverTone": "amber", "impact": "**`100%` audio & image flag accuracy** in `evals/` before downstream LLM invocation."},
            {"feature": "Image & Video Visual Privacy Moderation", "files": ["multimodal_moderation/agents/image_agent.py", "multimodal_moderation/agents/video_agent.py"], "riskEliminated": "Faces, ID badges, or disturbing/low-quality media leaking into training simulations.", "lever": "Multimodal Trust", "leverTone": "purple", "impact": "**`100%` image flag accuracy** across product photos and uploaded clips."},
            {"feature": "Stateful Gemini 2.5 Customer Persona Simulator", "files": ["multimodal_moderation/gradio_app.py", "multimodal_moderation/agents/customer_agent.py"], "riskEliminated": "Senior support supervisors pulled off live queues for repetitive onboarding roleplay.", "lever": "Onboarding Velocity", "leverTone": "cyan", "impact": "Delivers **24/7 realistic escalation practice** with real-time moderation rationale coaching."},
            {"feature": "Arize Phoenix OpenTelemetry + OpenInference", "files": ["multimodal_moderation/tracing.py"], "riskEliminated": "Untraceable blocked turns or disconnected moderation vs. LLM customer latency spans.", "lever": "Auditability", "leverTone": "blue", "impact": "Unified `conversation -> chat_turn` trace trees on `:6006` for instant QA/Legal replay."},
            {"feature": "55-Test Offline `TestModel` CI + `LLMJudge` Evals", "files": ["evals/common_evaluators.py", ".github/workflows/ci.yml"], "riskEliminated": "Silent regressions in moderation schemas or brittle live API CI dependencies.", "lever": "Release Velocity", "leverTone": "blue", "impact": "**`55/55` offline CI gates** + multi-modality `pydantic-evals` `LLMJudge` suites."}
        ],
        "valueMermaid": """flowchart LR
  subgraph Controls["Multimodal Guardrail Controls"]
    C1["HTTPBearer + Magic-Byte Gate (<5MB)"]
    C2["4 Pydantic AI Modality Agents"]
    C3["Arize Phoenix OTel Span Tree"]
  end
  subgraph Mech["Operational Mechanism"]
    M1["Rejects Spoofed/Oversized Media"]
    M2["Inline Audio ASR + Image/Text PII Block"]
    M3["Unified Session Traceability"]
  end
  subgraph ROI["Commercial Business Value"]
    V1["24/7 Automated Agent Coaching"]
    V2["Zero Multimodal PII / Tone Exposure"]
    V3["Drop-In Reuse Across Zendesk/Slack"]
  end
  C1 --> M1 --> V1
  C2 --> M2 --> V2
  C3 --> M3 --> V3""",
        "simulator": {
            "id": "voxcoach",
            "title": "Contact-Center Coaching & Multimodal PII Risk Simulator",
            "subtitle": "Models annual senior supervisor coaching hours reclaimed and multimodal PII/tone incidents blocked pre-inference.",
            "sliders": [
                {"id": "simTrainees", "label": "Support Agents Onboarded / Upskilled Annually", "min": 50, "max": 5000, "step": 50, "default": 400, "unit": "agents/yr"},
                {"id": "simHrsSaved", "label": "Supervisor Roleplay Hours Saved per Agent", "min": 2, "max": 24, "step": 1, "default": 8, "unit": "hrs"}
            ],
            "footnote": "Grounded in repo benchmarks: `55/55` offline pytest gates + `100%` text/image/audio flag accuracy (`evals/`); models automated guardrail screening across `12` simulated turns per agent."
        },
        "stakeholders": [
            {"role": "VP Customer Experience", "metric": "24/7 Escalation Readiness", "pitch": "Accelerates new-hire ramp time with realistic stateful AI customer simulations instead of scheduling scarce senior leads."},
            {"role": "CISO / Data Protection Officer", "metric": "100% Audio/Image PII Block", "pitch": "Halts spoken SSNs, faces, and hostile replies in FastAPI middleware before external storage or downstream LLMs."},
            {"role": "Head of AI Platform", "metric": "Decoupled Microservice + OTel", "pitch": "Clean `:8000` OpenAPI service and Phoenix OTLP traces drop into any support stack without rewriting UI code."},
            {"role": "QA & Compliance Lead", "metric": "55/55 Offline CI + Phoenix", "pitch": "Audits every flagged voice/image turn via linked OpenInference spans and deterministic `TestModel` CI regression suites."}
        ]
    },
    "pulmoscan-hardware-aware-onnx-radiology": {
        "bizKicker": "BUSINESS VALUE & ROI · HOSPITAL GPU TCO & CLINICAL EDGE SLA",
        "bizHeadline": "Cutting Medical Vision Compute 98.46% to Unlock Sub-Millisecond Triage & Ward CPU Deployment",
        "executiveSummary": (
            "Naive medical imaging pipelines commonly upsample native 64×64 diagnostic scans to 224×224 just to satisfy off-the-shelf ResNet-18 "
            "defaults—wasting 99.69% of FLOPs, inflating GPU VRAM to 330.5 MB, and failing real-time triage latency SLAs. PulmoScan eliminates upsampling, "
            "applies depthwise-separable convolutions, and compiles to a 2.77 MB FP16 ONNX graph that meets 5/5 clinical SLAs."
        ),
        "bizKpis": [
            {"val": "21.9x Faster", "lbl": "Peak Batch Throughput", "sub": "1,245 -> 27,295.79 sps (BS=64)"},
            {"val": "15.4x Smaller", "lbl": "Weight Footprint", "sub": "42.64 MB FP32 -> 2.77 MB FP16 ONNX"},
            {"val": "0.828 ms", "lbl": "BS=1 Triage Latency", "sub": "3.5x Faster vs Baseline (2.91 ms)"},
            {"val": "98.97%", "lbl": "Clinical Sensitivity", "sub": "386 TP / 4 FN (Meets >98% SLA)"}
        ],
        "pilotTrap": {
            "title": "Why Off-the-Shelf Vision Baselines Fail Clinical Economics & Edge Hardware",
            "points": [
                "Hidden `224x224` interpolation burns `99.69%` of FLOPs on synthetic pixels and bloats activation VRAM by `225.7 MB`.",
                "Eager PyTorch `BS=1` Python dispatch (`4.34 ms`) misses `< 3.0 ms` real-time PACS triage latency targets.",
                "A `42.64 MB` FP32 ResNet-18 cannot run efficiently on air-gapped clinic CPU workstations without dedicated GPUs."
            ]
        },
        "prodOutcome": {
            "title": "Commercial Outcomes Delivered by This Architecture",
            "points": [
                "`98.46%` FLOP reduction (`0.0281 GFLOPs`) slashes cloud GPU inference fleet requirements by an order of magnitude.",
                "`2.77 MB` FP16 ONNX (`15.25 MB` peak GPU VRAM) co-locates dozens of clinical models on a single T4 or CPU workstation.",
                "`98.97%` clinical sensitivity (`386 TP, 4 FN` on `n=624`) ensures speedups never compromise pediatric pneumonia detection safety."
            ]
        },
        "featureValueMap": [
            {"feature": "Native 64×64 + Depthwise Separable CNN", "files": ["src/pulmoscan/architecture_optimization.py", "src/pulmoscan/model.py"], "riskEliminated": "99.69% FLOPs & 225.7 MB VRAM wasted on artificial 224×224 image upsampling.", "lever": "Cloud GPU TCO", "leverTone": "emerald", "impact": "**`-98.46%` FLOPs** (`0.0281 GFLOPs`) and `330.5 MB -> 91.2 MB` PyTorch peak memory."},
            {"feature": "ONNX-Safe `channels_last` Hook", "files": ["src/pulmoscan/architecture_optimization.py"], "riskEliminated": "NHWC memory layout hooks breaking static ONNX opset-17 graph export.", "lever": "Runtime Portability", "leverTone": "cyan", "impact": "Cuts `Memory Ops` overhead to **`1.5%`** while preserving clean `NCHW` ONNX export."},
            {"feature": "FP16 ONNX Runtime (`CUDAExecutionProvider`)", "files": ["src/pulmoscan/deployment.py", "deployment/model_repository/pulmoscan_pneumonia_prod/1/model.onnx"], "riskEliminated": "Eager PyTorch dispatch (`4.34 ms`) missing `<3 ms` BS=1 clinical triage SLAs.", "lever": "Clinical Triage SLA", "leverTone": "blue", "impact": "**`0.828 ms` (`BS=1`)** and **`27,295.79 sps` (`BS=64`)** in `2.77 MB` / `15.25 MB` VRAM."},
            {"feature": "Clinical Safety Gate (`PneumoniaMNIST` n=624)", "files": ["src/pulmoscan/evaluation.py", "src/pulmoscan/data_loader.py"], "riskEliminated": "Aggressive model compression silently missing pediatric pneumonia cases.", "lever": "Patient Safety", "leverTone": "amber", "impact": "Holds **`98.97%` clinical sensitivity** (`386 TP`, `4 FN`), exceeding the `>98%` safety SLA."},
            {"feature": "OpenVINO INT8 Hospital Workstation Config", "files": ["deployment/openvino_hospital_config.yaml"], "riskEliminated": "Clinic sites lacking discrete NVIDIA GPUs blocked from automated screening.", "lever": "Edge Portability", "leverTone": "purple", "impact": "Enables local **4-thread CPU INT8 inference (`96 MB` pool)** on ward PCs."},
            {"feature": "`pulmoscan` CLI & Offline ONNX Runtime CI", "files": ["src/pulmoscan/cli.py", "tests/test_onnx_deployment_and_cli.py", ".github/workflows/ci.yml"], "riskEliminated": "Regressions in FP16 ONNX finite logits or SLA telemetry going undetected.", "lever": "Release Reliability", "leverTone": "blue", "impact": "Live `onnxruntime` CPU inference & `5/5` SLA audit run automatically in GitHub Actions."}
        ],
        "valueMermaid": """flowchart LR
  subgraph Controls["Hardware-Aware Optimizations"]
    P1["Native 64x64 + DW-Sep Convs"]
    P2["Export-Safe channels_last Hook"]
    P3["FP16 ONNX + OpenVINO INT8"]
  end
  subgraph Mech["Compute & Memory Gains"]
    M1["-98.46% FLOPs (0.0281G)"]
    M2["1.5% Mem Ops Overhead"]
    M3["2.77 MB Model / 0.828ms BS=1"]
  end
  subgraph ROI["Hospital & Edge Value"]
    V1["21.9x Higher PACS Throughput"]
    V2["Clinic CPU Edge Deployment"]
    V3["98.97% Clinical Safety Preserved"]
  end
  P1 --> M1 --> V1
  P2 --> M2 --> V2
  P3 --> M3 --> V3""",
        "simulator": {
            "id": "pulmoscan",
            "title": "Radiology Screening Throughput & Cloud GPU Consolidation Simulator",
            "subtitle": "Models annual diagnostic scan capacity and GPU instance reduction (`27,295 sps` ONNX FP16 vs `1,245 sps` FP32 baseline).",
            "sliders": [
                {"id": "simScans", "label": "Monthly Chest Radiographs Screened", "min": 50000, "max": 5000000, "step": 50000, "default": 500000, "unit": "scans/mo"},
                {"id": "simGpuRate", "label": "Cloud T4 GPU Instance Cost", "min": 300, "max": 1200, "step": 50, "default": 550, "unit": "$/mo"}
            ],
            "footnote": "Grounded in repo benchmarks: Baseline T4 FP32 = `1,245 sps` (`330.5 MB` peak); FP16 ONNX Runtime = `27,295.79 sps` (`2.77 MB`, `15.25 MB` peak, `-98.46%` FLOPs) with `98.97%` clinical sensitivity."
        },
        "stakeholders": [
            {"role": "Chief Medical Information Officer", "metric": "98.97% Sensitivity · 5/5 SLAs", "pitch": "Preserves pediatric pneumonia recall (`386/390`) while delivering sub-millisecond PACS triage turnaround."},
            {"role": "VP Infrastructure / FinOps", "metric": "-98.46% FLOPs · 21.9× Speed", "pitch": "Consolidates dedicated GPU inference nodes down to a `2.77 MB` ONNX / `15.25 MB` VRAM footprint."},
            {"role": "Hospital IT / Edge Ops", "metric": "Zero-GPU Ward Option", "pitch": "Ships pre-tuned Intel OpenVINO CPU INT8 (`96 MB` pool) config for local hospital workstations."},
            {"role": "Clinical AI Quality Lead", "metric": "Live ONNX CI Gate", "pitch": "Validates finite `[1, 2]` logits, shape contracts, and 8-experiment ablation lineage on every pull request."}
        ]
    },
    "pulsewire-llm-inference-acceleration-engine": {
        "bizKicker": "BUSINESS VALUE & ROI · SELF-HOSTED GPU SERVING & VRAM FINOPS",
        "bizHeadline": "Unlocking 94.1 tok/s Multi-GPU Serving & -56.4% VRAM Density Without Breaking Weight-Tied LLMs",
        "executiveSummary": (
            "Self-hosting Llama-class models fails unit-economics review when uncached tail latencies spike, naive quantization degrades throughput, "
            "or unstructured pruning secretly duplicates 500 MB `lm_head` tensors. PulseWire benchmarks 9 empirical serving configurations on Tesla T4 "
            "to map exact latency, VRAM density, DeepSpeed Tensor Parallelism, and lossless 3B+1B speculative decoding tradeoffs."
        ),
        "bizKpis": [
            {"val": "94.11 tok/s", "lbl": "4-GPU DeepSpeed TP", "sub": "0.2633 s Mean · 95.34 tok/s PP"},
            {"val": "-56.4%", "lbl": "4-bit NF4 Peak VRAM", "sub": "1,041.3 MB vs 2,390.3 MB"},
            {"val": "-32.2%", "lbl": "KV-Cache P99 Tail Cut", "sub": "0.8995 s -> 0.6103 s (0 Loss)"},
            {"val": "~500 MB", "lbl": "lm_head Memory Saved", "sub": "Weight-Tied Pruning Guard"}
        ],
        "pilotTrap": {
            "title": "Why Naive Self-Hosted LLM Deployments Overprovision Expensive GPUs",
            "points": [
                "Disabling or misconfiguring KV-caching drives P99 latency up nearly 50% on autoregressive generation.",
                "Blindly pruning `lm_head` alongside decoder layers breaks PyTorch weight-tying and silently leaks `~500 MB` VRAM.",
                "Shipping `bitsandbytes` `LLM.int8()` for single-stream `BS=1` APIs on Turing T4 doubles latency (`1.9147 s`) via dequantization.",
                "Evaluating Pipeline Parallelism only at `B=1` misses `2.4×` throughput scaling unlocked by micro-batching (`B=16, mbs=4`)."
            ]
        },
        "prodOutcome": {
            "title": "Commercial Outcomes Delivered by This Architecture",
            "points": [
                "4-bit NF4 (`1,041.3 MB` peak VRAM) fits `Llama-3.2-1B` comfortably on commodity edge GPUs alongside other services.",
                "4-GPU DeepSpeed TP (`94.11 tok/s`, `0.2633 s`) and micro-batched PP (`95.34 tok/s`) deliver real-time editorial SLAs.",
                "Speculative decoding (`3B + 1B`, `K=3`) preserves exact `3B` editorial quality (`0.2187` ROUGE-1) with `+4.0%` speedup."
            ]
        },
        "featureValueMap": [
            {"feature": "GQA KV-Caching (`use_cache=True`)", "files": ["src/pulsewire/compression.py"], "riskEliminated": "Uncached autoregressive recomputation inflating P99 tail latency (`0.8995 s`).", "lever": "Tail Latency SLA", "leverTone": "emerald", "impact": "**`-32.2%` P99 latency** (`0.6103 s`) & `+24.4%` throughput with **`0` ROUGE loss**."},
            {"feature": "Weight-Tied `lm_head` Pruning Guard", "files": ["src/pulsewire/compression.py"], "riskEliminated": "Pruning `lm_head` alongside decoder layers, detaching shared weights & leaking VRAM.", "lever": "VRAM Hygiene", "leverTone": "amber", "impact": "Preserves shared `[128256, 2048]` pointer, saving **`~500 MB`** VRAM duplication."},
            {"feature": "Stage-Isolated 4-bit NF4 & 8-bit INT8 PTQ", "files": ["src/pulsewire/telemetry.py"], "riskEliminated": "Cumulative CUDA allocator pollution masking true per-stage VRAM footprints.", "lever": "GPU Memory Density", "leverTone": "purple", "impact": "4-bit NF4 cuts isolated peak VRAM **`-56.4%`** (`1,041.3 MB`) on Tesla T4."},
            {"feature": "4-GPU DeepSpeed Tensor & Pipeline Parallelism", "files": ["src/pulsewire/parallelism.py", "docs/technical_report.md"], "riskEliminated": "Sequential `B=1` pipeline hops (`39.2 tok/s`) & single-GPU memory ceilings.", "lever": "Serving Throughput", "leverTone": "blue", "impact": "**`94.11 tok/s` (TP)** / **`95.34 tok/s` (PP B=16)** and **`-75%` per-GPU weights (`589.3 MB`)**."},
            {"feature": "Lossless `3B+1B` Speculative K-Sweep", "files": ["src/pulsewire/speculative.py", "benchmarks/k_sweep.json"], "riskEliminated": "Quality-degrading compression in premium editorial or customer-facing tiers.", "lever": "Quality-Preserving Speed", "leverTone": "cyan", "impact": "**`0.2187` exact 3B ROUGE-1** at **`24.56 tok/s`** (`K=3`, `+4.0%` boost)."},
            {"feature": "`pulsewire` CLI & 7-Gate CPU Offline CI", "files": ["src/pulsewire/cli.py", "tests/test_compression_and_parallelism.py", ".github/workflows/ci.yml"], "riskEliminated": "Broken layer sharding boundaries or weight-tying regressions in CI.", "lever": "Release Velocity", "leverTone": "blue", "impact": "**`7/7` CPU-offline pytest gates** verifying invariants without requiring GPUs in CI."}
        ],
        "valueMermaid": """flowchart LR
  subgraph Controls["9-Stage Acceleration Controls"]
    A1["GQA KV-Cache + lm_head Guard"]
    A2["Stage-Isolated 4-bit NF4"]
    A3["DeepSpeed TP + 3B+1B Speculative"]
  end
  subgraph Mech["Hardware Telemetry"]
    M1["-32.2% P99 Latency (0 Loss)"]
    M2["1,041.3 MB Peak VRAM (-56.4%)"]
    M3["94.11 tok/s TP · 0.2187 R1 Spec"]
  end
  subgraph ROI["GPU Serving Economics"]
    V1["Tighter API p99 SLAs"]
    V2["Higher Model Density per GPU"]
    V3["Zero-Quality-Loss Premium Tier"]
  end
  A1 --> M1 --> V1
  A2 --> M2 --> V2
  A3 --> M3 --> V3""",
        "simulator": {
            "id": "pulsewire",
            "title": "Self-Hosted LLM Token Throughput & GPU Fleet Savings Simulator",
            "subtitle": "Compares uncached FP16 baseline (`33.54 tok/s`) against KV-Cached (`41.71 tok/s`) and 4-GPU DeepSpeed TP (`94.11 tok/s`).",
            "sliders": [
                {"id": "simTokensM", "label": "Monthly Output Tokens Served (Millions)", "min": 10, "max": 1000, "step": 10, "default": 150, "unit": "M tok/mo"},
                {"id": "simGpuHr", "label": "GPU Hourly Cost (Tesla T4 Node)", "min": 0.35, "max": 2.50, "step": 0.05, "default": 0.55, "unit": "$/hr"}
            ],
            "footnote": "Grounded in repo benchmarks (`N=50` T4): Baseline `33.54 tok/s` (`2,385.3 MB`), KV-Cache `41.71 tok/s` (`-32.2%` P99), NF4 `1,041.3 MB` peak (`-56.4%`), and DeepSpeed 4-GPU TP `94.11 tok/s` (`2.81×` single-stream)."
        },
        "stakeholders": [
            {"role": "VP Infrastructure / FinOps", "metric": "2.81× Speed · -56.4% VRAM", "pitch": "Avoids premature A100 upgrades by maximizing T4/L4 throughput via DeepSpeed TP and micro-batched PP."},
            {"role": "Head of AI / ML Platform", "metric": "Empirical No-Go Guardrails", "pitch": "Prevents costly production mistakes (unstructured L1 pruning & BS=1 INT8 dequant) with reproducible T4 evidence."},
            {"role": "Editorial / Product Lead", "metric": "0.2187 Exact 3B ROUGE-1", "pitch": "Delivers flagship 3B summary quality faster via lossless 1B speculative draft verification."},
            {"role": "Platform Reliability Lead", "metric": "7/7 CPU CI + Tiered Spec", "pitch": "Separates Tier-1 `<0.6s` Triton/TRT-LLM serving from Tier-2 speculative decoding behind CI invariant gates."}
        ]
    },
    "vericount-grpo-verifiable-reasoning-rl": {
        "bizKicker": "BUSINESS VALUE & ROI · RLVR SMALL-MODEL SPECIALIZATION",
        "bizHeadline": "Replacing Expensive Frontier Reasoning APIs With a 92.3%-Accurate 3B QLoRA Model Trained via GRPO",
        "executiveSummary": (
            "Enterprises often pay $15/1M tokens for frontier reasoning APIs on structured verification, counting, and schema-checked tasks because "
            "3B–7B models suffer BPE sub-word hallucinations (68.6% baseline). VeriCount proves that Unsloth 4-bit QLoRA (r=64) + vLLM rollouts + "
            "5 deterministic GRPO verifiable rewards lifts a compact Qwen2.5-3B model to 92.3% accuracy and 1.000 XML compliance in 125 steps."
        ),
        "bizKpis": [
            {"val": "68.6 -> 92.3%", "lbl": "Verifiable Accuracy", "sub": "+23.7 pp in 125 GRPO Steps"},
            {"val": "1.000", "lbl": "Strict XML Schema Rate", "sub": "Zero Reward-Model Overhead"},
            {"val": "0.203 KL", "lbl": "Bounded KL Stability", "sub": "Zero Mode Collapse Verified"},
            {"val": "4-bit 3B", "lbl": "Single-GPU Footprint", "sub": "Unsloth QLoRA r=64 + vLLM"}
        ],
        "pilotTrap": {
            "title": "Why Frontier-Only Reasoning or Classical PPO Pilots Stall in Production",
            "points": [
                "Sending high-volume structured verification workloads to frontier reasoning APIs inflates token COGS by 10×–30×.",
                "Classical PPO requires training and hosting a separate neural reward model + critic network, doubling GPU memory.",
                "Outcome-only rewards let sub-word tokenization mistakes persist inside chain-of-thought traces."
            ]
        },
        "prodOutcome": {
            "title": "Commercial Outcomes Delivered by This Architecture",
            "points": [
                "Five deterministic Python reward functions eliminate neural reward-model training cost and reward hacking.",
                "`Qwen2.5-3B` reaches `92.3%` implied accuracy with `1.000` `<reasoning>/<answer>` XML schema adherence.",
                "Self-hosted `4-bit` 3B adapter runs cleanly on single-GPU `vLLM` PagedAttention at a fraction of frontier API pricing."
            ]
        },
        "featureValueMap": [
            {"feature": "5 Deterministic Verifiable Reward Gates", "files": ["src/vericount/rewards.py", "tests/test_rewards.py"], "riskEliminated": "Costly neural reward model training & ungrounded CoT hallucinations.", "lever": "Accuracy & FinOps", "leverTone": "emerald", "impact": "**`+23.7 pp` accuracy (`68.6% -> 92.3%`)** and **`0.985` stepwise reasoning**."},
            {"feature": "Stepwise Spelling & XML Schema Enforcers", "files": ["src/vericount/rewards.py", "src/vericount/dataset.py"], "riskEliminated": "Sub-word BPE blindness & unparseable free-form outputs breaking downstream code.", "lever": "Schema Reliability", "leverTone": "cyan", "impact": "**`1.000` XML compliance** and `-0.155 -> +1.106` spelling consistency gain."},
            {"feature": "Unsloth 4-bit QLoRA (`r=64, alpha=64`) Config", "files": ["src/vericount/trainer.py", "configs/grpo_lora_adapter/adapter_config.json"], "riskEliminated": "Multi-node FP16 PPO clusters required for reasoning model alignment.", "lever": "Training Compute", "leverTone": "blue", "impact": "Converges in **`125` steps** on single-GPU hardware via `4-bit` NF4 adapters."},
            {"feature": "`vLLM` PagedAttention Rollout Engine", "files": ["src/vericount/trainer.py", "configs/grpo_lora_adapter/trainer_card.md"], "riskEliminated": "Slow sequential PyTorch rollouts stalling GRPO group-relative sampling.", "lever": "Iteration Velocity", "leverTone": "amber", "impact": "Generates `8` rollouts/step co-located with `TRL GRPOTrainer`."},
            {"feature": "Windowed 125-Step KL & Reward Telemetry", "files": ["src/vericount/telemetry.py", "benchmarks/training_metrics_125steps.csv"], "riskEliminated": "Unmonitored reward hacking or KL collapse during RL post-training.", "lever": "Safety Governance", "leverTone": "purple", "impact": "Verifies smooth **`2.718 -> 5.344` reward** at bounded **`KL = 0.203`**."},
            {"feature": "`vericount` CLI & Offline Reward Pytest CI", "files": ["src/vericount/cli.py", "tests/test_telemetry_and_cli.py", ".github/workflows/ci.yml"], "riskEliminated": "Silent reward-function regressions or CLI breakage during experiment iteration.", "lever": "Release Velocity", "leverTone": "blue", "impact": "Runs deterministic offline reward, dataset, and telemetry assertions on every commit."}
        ],
        "valueMermaid": """flowchart LR
  subgraph Controls["RLVR Post-Training Controls"]
    R1["Unsloth 4-bit QLoRA + vLLM Rollouts"]
    R2["5 Deterministic Verifiable Rewards"]
    R3["KL-Bounded GRPO Updates (0.203)"]
  end
  subgraph Mech["Policy Specialization"]
    M1["Zero Critic / Reward-Model VRAM"]
    M2["Stepwise Count (0.985) + XML (1.000)"]
    M3["68.6% -> 92.3% Accuracy in 125 Steps"]
  end
  subgraph ROI["Commercial Business Value"]
    V1["10x+ Lower Inference API Spend"]
    V2["Deterministic XML Schema SLA"]
    V3["Owned Single-GPU Domain Weights"]
  end
  R1 --> M1 --> V1
  R2 --> M2 --> V2
  R3 --> M3 --> V3""",
        "simulator": {
            "id": "vericount",
            "title": "Distilled 3B RLVR vs. Frontier Reasoning API Cost Simulator",
            "subtitle": "Models annual API savings from routing verifiable structured reasoning tasks to a `92.3%`-accurate self-hosted `Qwen2.5-3B` GRPO adapter.",
            "sliders": [
                {"id": "simTasksMo", "label": "Monthly Structured Reasoning Tasks", "min": 100000, "max": 10000000, "step": 100000, "default": 1000000, "unit": "tasks/mo"},
                {"id": "simFrontierCost", "label": "Frontier Reasoning Cost per 1,000 Tasks", "min": 1.0, "max": 10.0, "step": 0.5, "default": 4.5, "unit": "$/1k"}
            ],
            "footnote": "Grounded in repo benchmarks: `Qwen2.5-3B-Instruct` (`4-bit QLoRA r=64`) lifted from `68.6% -> 92.3%` implied accuracy (`1.000` XML compliance, `KL=0.203`) in `125` GRPO steps; compares against self-hosted `vLLM` at `~$0.25/1k` tasks."
        },
        "stakeholders": [
            {"role": "CTO / Head of AI", "metric": "92.3% Compact 3B Accuracy", "pitch": "Proves domain-specific RLVR closes BPE reasoning gaps on small owned models instead of locking into frontier APIs."},
            {"role": "VP Engineering / FinOps", "metric": ">90% Reasoning Token Savings", "pitch": "Replaces multi-dollar per-1k reasoning API calls with single-GPU `vLLM` PagedAttention serving."},
            {"role": "ML Platform Lead", "metric": "Zero-Critic GRPO Stack", "pitch": "Eliminates fragile neural reward models using 5 unit-tested deterministic Python verifiers."},
            {"role": "Applied AI Compliance Lead", "metric": "1.000 XML · KL=0.203", "pitch": "Guarantees parseable `<reasoning>/<answer>` audit outputs with bounded policy divergence."}
        ]
    },
    "thoraxiq-dicom-pneumonia-fda-triage": {
        "bizKicker": "BUSINESS VALUE & ROI · FDA 510(K) RADIOLOGY WORKLIST TRIAGE",
        "bizHeadline": "Prioritizing Acute Chest X-Rays in 28 ms on Standard Hardware With Grad-CAM & FDA 510(k) Auditability",
        "executiveSummary": (
            "Hospital radiology departments face growing chest X-ray backlogs where critical pneumonia cases sit behind routine outpatient scans. "
            "ThoraxIQ screens raw PACS DICOM studies in 28 ms on standard CPU hardware, rejects corrupted or wrong-modality scans deterministically, "
            "and provides spatial Grad-CAM overlays plus an FDA 510(k) validation dossier."
        ),
        "bizKpis": [
            {"val": "28 ms CPU", "lbl": "Standard CPU Latency", "sub": "No Dedicated GPU Node Needed"},
            {"val": "F1 = 0.72", "lbl": "Patient-Split Accuracy", "sub": "Zero Repeat-Patient Leakage"},
            {"val": "Grad-CAM", "lbl": "Clinician Trust Overlay", "sub": "Lung-Field Visual Verification"},
            {"val": "FDA 510(k)", "lbl": "SaMD Submission Pack", "sub": "Full Clinical Matrix Documented"}
        ],
        "pilotTrap": {
            "title": "Why Unvalidated Academic Radiology Models Fail Hospital Procurement",
            "points": [
                "Random image splits leak repeat ICU patients into validation, inflating accuracy metrics before failing on new patients.",
                "Lack of DICOM modality/body-part checks lets non-chest CT/MR studies crash preprocessing or produce nonsense scores.",
                "Black-box probabilities without Grad-CAM visual grounding trigger radiologist rejection and SaMD regulatory delays."
            ]
        },
        "prodOutcome": {
            "title": "Commercial Outcomes Delivered by This Architecture",
            "points": [
                "28 ms CPU inference runs directly alongside existing hospital PACS/worklist servers without costly GPU retrofits.",
                "Deterministic `dicom_gatekeeper.py` enforces `DX`/`CR` modality and patient metadata integrity before inference.",
                "Bundled Grad-CAM overlays and `FDA_510k_Submission.md` accelerate clinical governance sign-off."
            ]
        },
        "featureValueMap": [
            {"feature": "DICOM Modality & Metadata Gatekeeper", "files": ["src/thoraxiq/dicom_gatekeeper.py"], "riskEliminated": "Wrong-modality DICOMs silently routed into pneumonia triage.", "lever": "Clinical Safety", "leverTone": "emerald", "impact": "Rejects non-`DX`/`CR` studies deterministically before tensor allocation."},
            {"feature": "Patient-ID Leakage-Free Validation", "files": ["configs/vgg16_pneumonia_arch.json"], "riskEliminated": "Over-optimistic lab scores collapsing on unseen patients.", "lever": "Regulatory Trust", "leverTone": "blue", "impact": "Verified **`F1 = 0.72` at `0.50` threshold** across strict patient splits."},
            {"feature": "28 ms CPU Inference Pipeline", "files": ["src/thoraxiq/preprocessing.py", "src/thoraxiq/cli.py"], "riskEliminated": "Expensive cloud GPU requirements blocking regional clinics.", "lever": "Infra TCO", "leverTone": "purple", "impact": "**`28 ms` CPU triage** cuts hardware cost vs. dedicated GPU clusters."},
            {"feature": "Grad-CAM Saliency Overlays", "files": ["docs/images/gradcam_examples.png"], "riskEliminated": "Opaque model scores rejected by attending radiologists.", "lever": "Clinician Adoption", "leverTone": "amber", "impact": "Highlights pulmonary infiltrate regions directly on the X-ray."},
            {"feature": "FDA 510(k) Validation Dossier", "files": ["docs/FDA_510k_Submission.md"], "riskEliminated": "Months of undocumented compliance back-and-forth.", "lever": "Time-to-Clearance", "leverTone": "cyan", "impact": "Pre-built SaMD intended-use, limits, and validation documentation."},
            {"feature": "Offline DICOM & CLI Pytest CI", "files": ["tests/test_thoraxiq.py", ".github/workflows/ci.yml"], "riskEliminated": "Silent regressions in DICOM tag parsing or windowing.", "lever": "Release Quality", "leverTone": "blue", "impact": "Automated offline CI verification against bundled `.dcm` samples."}
        ],
        "valueMermaid": """flowchart LR
  subgraph Controls["Clinical DICOM Controls"]
    C1["DICOM Gatekeeper (DX/CR)"]
    C2["28 ms CPU VGG16 + Grad-CAM"]
    C3["FDA 510(k) Validation Pack"]
  end
  subgraph Mech["Operational Mechanism"]
    M1["Blocks Wrong-Modality Studies"]
    M2["Flags High-Risk Scans + Heatmaps"]
    M3["Documents Bounds & Patient Splits"]
  end
  subgraph ROI["Hospital Value"]
    V1["Zero Silent PACS Misrouting"]
    V2["Faster Acute Pneumonia Turnaround"]
    V3["Accelerated SaMD Governance"]
  end
  C1 --> M1 --> V1
  C2 --> M2 --> V2
  C3 --> M3 --> V3""",
        "simulator": {
            "id": "thoraxiq",
            "title": "Hospital Radiology Worklist Triage & CPU TCO Simulator",
            "subtitle": "Models annual chest X-ray screening hours and urgent pneumonia worklist prioritization at 28 ms CPU latency.",
            "sliders": [
                {"id": "simXrays", "label": "Monthly Chest DICOM Studies Processed", "min": 5000, "max": 200000, "step": 5000, "default": 25000, "unit": "studies/mo"},
                {"id": "simPosPct", "label": "Acute Pneumonia Positivity Rate", "min": 5, "max": 25, "step": 1, "default": 12, "unit": "%"}
            ],
            "footnote": "Grounded in repo benchmarks: `28 ms` CPU inference per DICOM (`~35 studies/sec` single-core), `F1 = 0.72` at `0.50` threshold, and patient-level leakage-free validation."
        },
        "stakeholders": [
            {"role": "Chief Radiology Officer", "metric": "28 ms + Grad-CAM", "pitch": "Elevates urgent pneumonia studies to the top of reading queues with visual lung-field confirmation."},
            {"role": "Regulatory / QA Lead", "metric": "FDA 510(k) Pack Ready", "pitch": "Patient-grouped splits, ROC/PR curves, and SaMD documentation streamline clearance."},
            {"role": "Hospital IT Director", "metric": "$0 GPU Retrofit", "pitch": "Runs cleanly on standard hospital CPU servers with strict DICOM modality gating."},
            {"role": "Clinical Safety Officer", "metric": "Zero Leakage Splits", "pitch": "Deterministic header checks + CI prevent silent clinical regression."}
        ]
    },
    "vigilantrx-faers-pharmacovigilance-agents": {
        "bizKicker": "BUSINESS VALUE & ROI · PHARMACOVIGILANCE & SIGNAL VERIFICATION",
        "bizHeadline": "Accelerating Drug-Safety Signal Reviews Across 21M FAERS Reports With Zero Hallucinated Statistics",
        "executiveSummary": (
            "Pharmaceutical safety teams spend days manually querying adverse-event databases, calculating disproportionality tables, and cross-checking "
            "PubMed literature for Periodic Benefit-Risk Evaluation Reports. VigilantRx automates 2×2 ROR/PRR biostatistics in deterministic Python "
            "while forcing LLM safety narratives through a strict numeric allowlist QC loop (97–100% score)."
        ),
        "bizKpis": [
            {"val": "21.05M", "lbl": "FAERS Reports Audited", "sub": "Automated 2x2 ROR / PRR Math"},
            {"val": "0 Numbers", "lbl": "Hallucinated Metrics", "sub": "Numeric Allowlist Enforced"},
            {"val": "97–100%", "lbl": "QC Loop Convergence", "sub": "ICH E2B(R3) Audit Lineage"},
            {"val": "13 / 13", "lbl": "Offline CI Pytest", "sub": "Verified Biostat Invariants"}
        ],
        "pilotTrap": {
            "title": "Why Unconstrained GenAI Fails Pharma Drug-Safety & GxP Review",
            "points": [
                "LLMs routinely hallucinate confidence intervals, patient counts, or p-values—a fatal compliance defect in pharmacovigilance.",
                "Manual ROR/PRR spreadsheet pulls across 21M FAERS records bottleneck post-market safety surveillance.",
                "Missing audit trails fail FDA/EMA Good Pharmacovigilance Practice (GVP) inspections."
            ]
        },
        "prodOutcome": {
            "title": "Commercial Outcomes Delivered by This Architecture",
            "points": [
                "Python `detector.py` computes exact 2×2 disproportionality (`METFORMIN ROR = 86.28`) across `21.05M` reports.",
                "Numeric allowlist QC gate guarantees `0` ungrounded statistics appear in any safety narrative (`97–100%` QC).",
                "Timestamped JSON audit artifacts provide end-to-end traceability for regulatory inspections."
            ]
        },
        "featureValueMap": [
            {"feature": "Deterministic 2×2 FAERS ROR/PRR Engine", "files": ["src/vigilantrx/detector.py"], "riskEliminated": "LLM arithmetic errors on post-market safety contingency tables.", "lever": "GxP Integrity", "leverTone": "emerald", "impact": "Exact disproportionality math across **`21.05M` FAERS reports**."},
            {"feature": "Numeric Allowlist Anti-Hallucination Guard", "files": ["src/vigilantrx/audit_logger.py"], "riskEliminated": "Fabricated counts or odds ratios entering regulatory safety drafts.", "lever": "Compliance Shield", "leverTone": "amber", "impact": "Enforces **`0` ungrounded numbers** via iterative QC (`97–100%`)."},
            {"feature": "PubMed Mechanistic Plausibility Agent", "files": ["src/vigilantrx/pharma_tools.py"], "riskEliminated": "Statistical spikes reported without biological mechanism context.", "lever": "Medical Depth", "leverTone": "blue", "impact": "Pairs FAERS signals directly with peer-reviewed literature evidence."},
            {"feature": "Per-Drug Immutable JSON Audit Logs", "files": ["data/audit_logs/audit_20261223_113126_METFORMIN.json"], "riskEliminated": "Unreproducible ad-hoc safety screening analyses.", "lever": "Audit Readiness", "leverTone": "purple", "impact": "Persists complete signal, QC, and critique lineage per drug."},
            {"feature": "ROR Forest & QC Convergence Visuals", "files": ["docs/images/faers_ror_forest_plot.png"], "riskEliminated": "Dense raw tables slowing medical reviewer sign-off.", "lever": "Reviewer Velocity", "leverTone": "cyan", "impact": "Visualizes confidence bounds and QC convergence at a glance."},
            {"feature": "13-Test Offline Biostat & QC CI", "files": ["tests/test_signal_detector.py", ".github/workflows/ci.yml"], "riskEliminated": "Silent regressions in contingency math or allowlist filters.", "lever": "Release Safety", "leverTone": "blue", "impact": "**`13/13` deterministic pytest gates** in GitHub Actions."}
        ],
        "valueMermaid": """flowchart LR
  subgraph Controls["Pharmacovigilance Controls"]
    P1["Python 2x2 ROR/PRR (21M FAERS)"]
    P2["Numeric Allowlist QC Critic"]
    P3["Immutable JSON Audit Trail"]
  end
  subgraph Mech["Operational Mechanism"]
    M1["Exact Disproportionality Math"]
    M2["Blocks Any Ungrounded Statistic"]
    M3["Logs Full Signal + Critique"]
  end
  subgraph ROI["Pharma Safety Value"]
    V1["Faster Signal Triage"]
    V2["Zero Metric Hallucinations"]
    V3["GVP Inspection Readiness"]
  end
  P1 --> M1 --> V1
  P2 --> M2 --> V2
  P3 --> M3 --> V3""",
        "simulator": {
            "id": "vigilantrx",
            "title": "Pharmacovigilance Signal Review & QC Capacity Simulator",
            "subtitle": "Models annual medical-reviewer hours reclaimed across post-market drug-event signal screens.",
            "sliders": [
                {"id": "simSignals", "label": "Monthly Drug-Event Signals Screened", "min": 20, "max": 1000, "step": 20, "default": 120, "unit": "signals/mo"},
                {"id": "simHrsSignal", "label": "Analyst Hours Saved per Signal Dossier", "min": 1, "max": 8, "step": 1, "default": 3, "unit": "hrs"}
            ],
            "footnote": "Grounded in repo benchmarks: `21.05M` FAERS reports, deterministic ROR/PRR calculation, `97–100%` QC loop convergence, and `13/13` CI gates."
        },
        "stakeholders": [
            {"role": "VP Pharmacovigilance", "metric": "97–100% QC · 0 Hallucinations", "pitch": "Cuts signal dossier turnaround from days to minutes without risking fabricated statistics."},
            {"role": "Regulatory / GxP QA", "metric": "Immutable JSON Lineage", "pitch": "Every drug screen writes an auditable numeric allowlist and critique log."},
            {"role": "Medical Affairs Lead", "metric": "FAERS + PubMed Synthesis", "pitch": "Combines statistical disproportionality directly with biological plausibility evidence."},
            {"role": "Head of Bio-AI Platform", "metric": "13/13 Offline CI Gates", "pitch": "Deterministic biostat tests prevent numerical or schema drift across releases."}
        ]
    },
    "finbert-sentiment-mlops-service": {
        "bizKicker": "BUSINESS VALUE & ROI · GATED FINTECH MLOPS & DRIFT SHIELD",
        "bizHeadline": "Preventing Stale or Drifted Market Sentiment Models From Reaching Trading & Risk APIs",
        "executiveSummary": (
            "In capital-markets NLP, deploying an unvalidated sentiment model or letting market-regime vocabulary drift go unnoticed corrupts downstream "
            "alpha signals and risk alerts. FinBERT pairs DVC data reproducibility, MLflow `@production` metric gates, Deepchecks NLP drift checks, "
            "and Prometheus latency/confidence telemetry inside an ECS-ready CI/CD pipeline."
        ),
        "bizKpis": [
            {"val": "0 Bad Deploys", "lbl": "MLflow @prod Gating", "sub": "Blocks Sub-Baseline Models"},
            {"val": "Deepchecks", "lbl": "Pre-Release Drift Gate", "sub": "Catches Regime Vocabulary Shift"},
            {"val": "DVC.lock", "lbl": "Byte-Exact Lineage", "sub": "Reproducible Headline Splits"},
            {"val": "Prom + Locust", "lbl": "SLA & Load Verified", "sub": "ECS Fargate Ready Container"}
        ],
        "pilotTrap": {
            "title": "Why Notebook-Trained Financial NLP Services Break in Live Markets",
            "points": [
                "Auto-deploying the newest checkpoint without metric/drift gates silently degrades live trading sentiment accuracy.",
                "Untracked CSV edits make it impossible to reproduce why yesterday's model behaved differently from today's.",
                "Standard HTTP 200 monitoring misses confidence collapse when new market events shift headline vocabulary."
            ]
        },
        "prodOutcome": {
            "title": "Commercial Outcomes Delivered by This Architecture",
            "points": [
                "`promote.py` + `run_deepchecks.py` block regressions and drifted splits before `@production` promotion.",
                "`dvc.yaml` + `dvc.lock` guarantee full data-to-checkpoint auditability for model risk teams.",
                "Prometheus `/metrics` exposes real-time inference latency and confidence histograms alongside Locust load verification."
            ]
        },
        "featureValueMap": [
            {"feature": "DVC Data & Parameter Lineage", "files": ["dvc.yaml", "dvc.lock", "params.yaml"], "riskEliminated": "Unreproducible training splits in regulated FinTech model audits.", "lever": "Model Risk Audit", "leverTone": "emerald", "impact": "100% deterministic headline dataset & split lineage."},
            {"feature": "Gated MLflow `@production` Promotion", "files": ["scripts/evaluate.py", "scripts/promote.py"], "riskEliminated": "Worse-performing candidate models overwriting production endpoints.", "lever": "Signal Integrity", "leverTone": "blue", "impact": "Promotes strictly when candidate beats baseline F1."},
            {"feature": "Deepchecks NLP Drift Gate", "files": ["scripts/run_deepchecks.py"], "riskEliminated": "Silent accuracy collapse during market-regime headline shifts.", "lever": "Drift Resilience", "leverTone": "amber", "impact": "Halts drifted batches pre-deploy inside automated CI."},
            {"feature": "FastAPI + Prometheus `/metrics`", "files": ["app/main.py", "prometheus.yml"], "riskEliminated": "Blind NLP endpoints lacking latency/confidence visibility.", "lever": "Observability", "leverTone": "purple", "impact": "Live latency and sentiment confidence telemetry."},
            {"feature": "Docker + Locust Concurrency Verification", "files": ["Dockerfile", "scripts/locustfile.py"], "riskEliminated": "Production ECS bottlenecks under market-open traffic spikes.", "lever": "Serving Uptime", "leverTone": "cyan", "impact": "Load-tested container image ready for AWS ECS rollout."},
            {"feature": "Automated CI/CD Workflow", "files": ["tests/test_api.py", ".github/workflows/ci-cd.yml"], "riskEliminated": "Broken API schemas or unverified releases shipping to prod.", "lever": "Release Velocity", "leverTone": "blue", "impact": "Automated unit & container build gates on every push."}
        ],
        "valueMermaid": """flowchart LR
  subgraph Controls["Gated FinBERT MLOps Controls"]
    F1["DVC Lineage + Deepchecks Drift"]
    F2["MLflow @production Metric Gate"]
    F3["FastAPI + Prometheus + Locust"]
  end
  subgraph Mech["Operational Mechanism"]
    M1["Blocks Drifted Splits Pre-Train"]
    M2["Blocks Sub-Baseline Checkpoints"]
    M3["Tracks Latency & Confidence Live"]
  end
  subgraph ROI["FinTech Business Value"]
    V1["Audit-Ready Model Governance"]
    V2["Zero Degraded Trading Signals"]
    V3["Predictable Market-Open SLAs"]
  end
  F1 --> M1 --> V1
  F2 --> M2 --> V2
  F3 --> M3 --> V3""",
        "simulator": {
            "id": "finbert",
            "title": "Financial Sentiment API Scale & Bad-Deploy Avoidance Simulator",
            "subtitle": "Models annual headline volume and automated drift/promotion gate checks across retraining cycles.",
            "sliders": [
                {"id": "simHeadlines", "label": "Monthly Financial Headlines Scored", "min": 50000, "max": 5000000, "step": 50000, "default": 500000, "unit": "items/mo"},
                {"id": "simRetrains", "label": "Monthly Retrain / Candidate Evaluations", "min": 2, "max": 60, "step": 2, "default": 12, "unit": "runs/mo"}
            ],
            "footnote": "Grounded in repo architecture: `DVC` pipeline lineage, gated `MLflow @production` promotion, `Deepchecks` NLP drift checks, and Prometheus `/metrics` telemetry."
        },
        "stakeholders": [
            {"role": "Head of Quant / Research", "metric": "0 Regressed Signal Deploys", "pitch": "Guarantees new FinBERT weights only go live when beating verified holdout F1."},
            {"role": "Model Risk / Compliance", "metric": "DVC + MLflow Lineage", "pitch": "Full dataset, hyperparameter, and drift-report provenance for every production tag."},
            {"role": "SRE / Platform Lead", "metric": "Prometheus + Locust SLA", "pitch": "Exposes latency/confidence histograms and load-tested ECS containers out of the box."},
            {"role": "MLOps Lead", "metric": "CI/CD Automated Gates", "pitch": "Replaces manual notebook handoffs with deterministic DVC + GitHub Actions pipelines."}
        ]
    }
}
