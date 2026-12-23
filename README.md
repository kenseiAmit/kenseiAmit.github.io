<div align="center">
  <img src="assets/og-card.png" alt="Amit Kumar — Engineering Portfolio" width="100%" />
  <br/><br/>
  <a href="https://kenseiamit.github.io"><img src="https://img.shields.io/badge/Live%20Portfolio-kenseiamit.github.io-2563EB?style=for-the-badge&logo=githubpages&logoColor=white" alt="Live Portfolio"/></a>
  <a href="https://kenseiamit.github.io/brief/"><img src="https://img.shields.io/badge/Custom%20Brief%20Builder-%2Fbrief%2F-10B981?style=for-the-badge&logo=vercel&logoColor=white" alt="Custom Brief Builder"/></a>
  <a href="https://github.com/kenseiAmit?tab=repositories"><img src="https://img.shields.io/badge/GitHub-%40kenseiAmit-0F172A?style=for-the-badge&logo=github&logoColor=white" alt="GitHub"/></a>
  <a href="mailto:kenseiamit@gmail.com"><img src="https://img.shields.io/badge/Contact-kenseiamit%40gmail.com-EA4335?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"/></a>
</div>

---

# Amit Kumar — Interactive Engineering Portfolio (`kenseiamit.github.io`)

Curated, audience-isolated engineering showcase featuring **4 domain-specific Editions** (each pairing 10 systems across **Agentic AI**, **RAG & Multimodal**, **AI Security & GRC**, and **GPU/Cloud MLOps**), dual-lens Technical & Business ROI case studies, interactive trace replays, and a dynamic **`/brief/`** shortlist builder.

### Portfolio Editions by Target Audience

| Audience Edition | Curated Focus | Direct Link |
| :--- | :--- | :--- |
| **General Tech & AI** | Cross-industry Agentic AI, RAG, Security & GPU Serving | [`kenseiamit.github.io/`](https://kenseiamit.github.io/) |
| **FinTech & Banking** | AML/SAR compliance, A2A banking, fraud & SEC Reg M | [`kenseiamit.github.io/fintech/`](https://kenseiamit.github.io/fintech/) |
| **Healthcare & Biotech** | Clinical triage, FAERS pharmacovigilance, EU AI Act & DICOM | [`kenseiamit.github.io/healthcare/`](https://kenseiamit.github.io/healthcare/) |
| **Enterprise & Retail** | Multimodal CX, retail ML, edge optimization & cloud MLOps | [`kenseiamit.github.io/enterprise/`](https://kenseiamit.github.io/enterprise/) |
| **Custom Brief Builder** | Shareable bespoke shortlist (`?for=<Client>&s=<slugs>`) | [`kenseiamit.github.io/brief/`](https://kenseiamit.github.io/brief/) |

### Local Preview & Build

```bash
# 1. Regenerate empirical charts from sibling repositories
python3 scripts/generate_recent_charts.py

# 2. Sync localized chart galleries into data/portfolio.json
python3 scripts/sync_recent_galleries.py

# 3. Build all 4 Edition pages, /brief/, and Edition OpenGraph cards
python3 scripts/build_editions.py

# 4. Build dual-lens Tech & Business Case Study pages + OG cards
python3 scripts/build_flagship_pages.py

# 5. Preview locally
python3 -m http.server 8080
```

## License

MIT License — © Amit Kumar (`@kenseiAmit`).
