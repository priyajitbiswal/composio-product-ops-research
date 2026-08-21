# AI Product Ops — 100-App Research Agent & Case Study


> **Autonomous research pipeline and evidence-backed case study investigating 100 enterprise and developer platforms across 10 categories to evaluate auth standards, credential friction, API surface breadth, MCP readiness, and toolkit buildability.**

---

## 📌 Executive Summary & Deliverables

| Deliverable | Location / Artifact | Description |
|---|---|---|
| **Interactive Case Study UI** | [`dist/index.html`](dist/index.html) | Standalone single-page analytical app styled to match [Composio](https://composio.dev/); readable in <2 mins without narration. |
| **Verified 100-App Dataset** | [`data/processed/apps_final.json`](data/processed/apps_final.json) & [`.csv`](data/processed/apps_final.csv) | Full research records across 18 schema dimensions with authoritative docs evidence URLs. |
| **Raw Baseline First Pass** | [`data/raw/first_pass_results.json`](data/raw/first_pass_results.json) | Immutable first-pass automated research data for transparent accuracy tracking. |
| **Human Audit Sample** | [`data/verification/human_verification_sample.json`](data/verification/human_verification_sample.json) | 25-app stratified ground-truth audit documenting hits, misses, and root causes. |
| **Pattern Insights** | [`data/processed/pattern_insights.json`](data/processed/pattern_insights.json) | Quantitative cluster statistics, category rankings, and blocker distributions. |
| **Test Suite** | [`tests/`](tests/) | Pytest suite validating schema enums, 100-app invariants, and metric reconciliation. |

---

## ⚡ Key Findings & Headline Patterns

### 1. Macro Quantitative Overview
- **72% Build-Ready Today**: 72 out of 100 apps provide publicly documented REST/GraphQL APIs with unblocked self-serve or trial developer access.
- **59% OAuth2 Dominance**: OAuth2 is the dominant authentication standard across the catalog, followed by Bearer Token/PAT (44%) and API Keys (38%). Basic auth (15%) remains prevalent in legacy helpdesks and developer APIs.
- **74% Existing MCP Ecosystem**: 74 apps already have active Official or Community Model Context Protocol (MCP) servers or Composio native toolkits.
- **14% Commercial / Partner Gating**: Enterprise platforms in private equity, legacy CRM, and payment processing require contracted seats ($10k+) or merchant underwriting.

### 2. The Four Strategic Clusters
```
┌──────────────────────────────────────────────────────────────────────────────────────┐
│  QUADRANT 1: Tier 1 Instant Wins (62 Apps)                                           │
│  • Developer Platforms, Productivity Suites, & Modern Helpdesks                      │
│  • Examples: GitHub, Stripe, Supabase, Notion, Linear, Airtable, Plain, Firecrawl     │
│  • Strategy: Ship immediately; self-serve token provisioning & existing MCP servers. │
├──────────────────────────────────────────────────────────────────────────────────────┤
│  QUADRANT 2: Enterprise Commercial Moats (14 Apps)                                   │
│  • Institutional Finance, Private Market Data, & Legacy Enterprise CRM               │
│  • Examples: PitchBook, DealCloud, Salesforce Commerce Cloud, Gladly, Paygent Connect│
│  • Strategy: BD outreach and enterprise partner agreements to unlock private sandboxes│
├──────────────────────────────────────────────────────────────────────────────────────┤
│  QUADRANT 3: Walled Gardens & Review Tiers (13 Apps)                                 │
│  • Ad Networks, Marketplaces, & Corporate Spend Platforms                            │
│  • Examples: Google Ads, Meta Ads, Amazon SP-API, LinkedIn Ads, Brex, Ramp           │
│  • Strategy: Sandbox toolkits buildable now; guide users through compliance review.  │
├──────────────────────────────────────────────────────────────────────────────────────┤
│  QUADRANT 4: Autonomous Skills & Local CLI (11 Apps)                                 │
│  • OSINT Tools, Diagram Engines, & AI Media Suites                                   │
│  • Examples: Sherlock, Mermaid CLI, YouTube Transcript, higgsfield, Devin, Twenty    │
│  • Strategy: Package as lightweight agent skills, CLI wrappers, or Docker runners.   │
└──────────────────────────────────────────────────────────────────────────────────────┘
```

---

## 🔬 Verification Proof & Accuracy Movement

To prevent silent hallucinations and ensure complete trustworthiness, the research was subjected to a 3-tier verification architecture:

```
[ Stage 1: Raw First Pass ] ──► [ Stage 2: Automated Verifier ] ──► [ Stage 3: Stratified Human Audit ]
        60.0% Sample Accuracy             88.0% Sample Accuracy                100.0% Audited Accuracy
```

### Transparent Error & Root Cause Breakdown (25-App Sample):
- **Miss 1 — Public Docs $\ne$ Free Developer Access**: The initial agent assumed *DealCloud*, *SE Ranking*, and *Gladly* were self-serve because their API references were indexed publicly. Verification flagged that credential provisioning requires paid enterprise contracts.
- **Miss 2 — Custom Header Auth**: *Copper* was initially classified as generic Bearer auth; manual audit caught the requirement for dual `X-PW-AccessToken` + `X-PW-UserEmail` headers.
- **Miss 3 — Local CLI vs Hosted API**: *Sherlock* and *Mermaid CLI* were initially classified as REST APIs; verification corrected them to `CLI Only`.
- **Miss 4 — Secondary MCP Discovery**: Secondary registry scans uncovered official GitHub MCP repositories for *Plain*, *Shopify*, *Cloudflare*, *Sentry*, *Stripe*, and *Devin* that were missed in shallow scans.

### What the Agent Automated vs Where Humans Were Essential:
- **Agent Automated**: Discovered 100+ developer portals, extracted structured schemas, indexed active MCP repositories, and executed consistency checks.
- **Human Essential**: Uncovered enterprise paywalls disguised as public docs, audited multi-header authentication signatures, and reviewed sandbox vs production compliance gates.

---

## 🏗️ System Architecture & Data Flow

```
data/raw/apps_seed.json (100 apps seed)
  │
  ├─► [src.research.runner]
  │     └─► data/raw/first_pass_results.json (Immutable First-Pass Baseline)
  │
  ├─► [src.verification.auto_verifier]
  │     └─► data/verification/auto_verified_results.json
  │
  ├─► [src.verification.human_verifier]
  │     ├─► data/verification/human_verification_sample.json (25-App Audit)
  │     └─► data/processed/apps_final.json & apps_final.csv (Ground Truth)
  │
  ├─► [src.analysis.patterns]
  │     └─► data/processed/pattern_insights.json (Metrics & 2x2 Matrix)
  │
  └─► [src.output.html_builder]
        └─► dist/index.html & dist/case_study.html (Standalone Interactive UI)
```

---

## 🚀 Quickstart & Reproduction

This project uses [`uv`](https://github.com/astral-sh/uv) for fast, deterministic virtual environments.

### 1. Install Dependencies
```bash
uv sync
```

### 2. Run the Full Research & Verification Pipeline
```bash
# Step 1: Generate canonical 100-app seed datasets
uv run python -m src.input.seed

# Step 2: Run first-pass research agent
uv run python -m src.research.runner

# Step 3: Run automated verification & secondary scans
uv run python -m src.verification.auto_verifier

# Step 4: Run stratified human verification & export final datasets
uv run python -m src.verification.human_verifier

# Step 5: Compute pattern aggregates and clusters
uv run python -m src.analysis.patterns

# Step 6: Build standalone HTML case study
uv run python -m src.output.html_builder
```

### 3. Run Automated Tests
```bash
uv run pytest
```

---

## 🖥️ Interactive Case Study UI Highlights

The generated case study at [`dist/index.html`](dist/index.html) is completely standalone (zero external JavaScript or CSS runtime dependencies):
- **Composio Visual Identity**: Dark canvas (`#030407`), `#51a2ff` brand blue, cyan gradient accents, `Geist` and `JetBrains Mono` typography, and the official Composio SVG logomark.
- **Interactive 100-App Matrix**: Instant client-side search across app names, categories, descriptions, auth methods, and blockers.
- **Multi-Dimensional Dropdowns & Quick-Filter Pills**: Filter by category (10), verdict (4), access type (5), MCP status (4), or 1-click pills (`⚡ Instant Wins`, `🔒 Enterprise Gated`, `🛡️ Review Gates`, `🛠️ CLI Skills`).
- **Expandable Evidence Drawers**: Click any row to view product descriptions, access policy nuances, research notes, and direct links to official documentation evidence citations.
- **One-Click Dataset Export**: Export the full 100-app verified research dataset directly from the page as **JSON** or **CSV**.

---

## 🌐 Deployment Instructions

Because `dist/index.html` is self-contained, it can be deployed in seconds to any static hosting provider:

```bash
# Vercel (Production deployment)
npx vercel --prod dist

# Or view locally in browser
xdg-open dist/index.html  # Linux
open dist/index.html      # macOS
```

---

## 📂 Repository Structure

```
├── AGENTS.md                  # Operational invariants and research rules
├── README.md                  # System overview and quickstart documentation
├── pyproject.toml             # Python configuration and dependencies
├── context/                   # Project context, rules, specs, and problem statement
│   ├── problem-statement.md   # Official take-home assignment brief
│   ├── project-overview.md    # Goals, scope, definitions, and 18 required schema fields
│   ├── architecture.md        # System architecture and immutability invariants
│   ├── code-standards.md      # Data schemas and validation standards
│   ├── ai-workflow-rules.md   # Anti-hallucination and verification guidelines
│   ├── ui-context.md          # Case study visual hierarchy and design tokens
│   └── progress-tracker.md    # Development log
├── data/
│   ├── raw/                   # apps_seed.json, first_pass_results.json
│   ├── verification/          # auto_verification_report.json, human_verification_sample.json
│   └── processed/             # apps_final.json, apps_final.csv, pattern_insights.json
├── dist/
│   └── index.html             # Standalone interactive HTML case study
├── src/
│   ├── input/                 # Canonical seed generator and dataset loader
│   ├── research/              # Docs discovery engine, schema extractor, and batch runner
│   ├── validation/            # Pydantic data models, enums, and consistency rules
│   ├── verification/          # Automated verifier and human sampling audit engines
│   ├── analysis/              # Pattern clustering, aggregate statistics, and 2x2 matrix
│   └── output/                # Standalone HTML case study generator
└── tests/                     # Deterministic test suite (models, validation, analysis)
```

---
