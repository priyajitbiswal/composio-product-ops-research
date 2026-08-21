# Project Overview

## One-Sentence Overview

Build an AI-driven research pipeline that investigates 100 specified apps and produces a trustworthy, evidence-backed dataset plus a self-explanatory HTML case study showing findings, patterns, agent workflow, and verification.

## Goals

1. Research all 100 assigned apps.
2. Capture category and one-line product description.
3. Capture authentication methods: OAuth2, API key, Basic, token, or other.
4. Determine self-serve vs gated credential access.
5. Characterize documented public REST/GraphQL/API surface and approximate breadth.
6. Identify existing MCP servers/integrations where evidence exists.
7. Produce a buildability verdict and principal blocker.
8. Attach evidence URLs to every substantive factual claim.
9. Automate research with an agent/pipeline rather than manually researching every app.
10. Add verification loops and human checks.
11. Measure first-pass accuracy and post-verification accuracy honestly.
12. Surface cross-app patterns and actionable easy wins vs outreach/gated opportunities.
13. Produce one polished HTML case study that a reviewer can understand in about two minutes.
14. Provide a runnable source repository and README.

## Core Flow

1. Load the fixed list of 100 apps.
2. For each app, identify authoritative documentation and developer resources.
3. Research auth, credential access, API surface, MCP availability, and buildability.
4. Extract normalized structured data.
5. Validate that claims have evidence.
6. Assign confidence and flag uncertain/gated/ambiguous cases.
7. Run automated verification/cross-checks.
8. Select a representative sample for human verification.
9. Record hits, misses, corrections, and accuracy movement.
10. Analyze aggregate patterns by category, auth, gating, API surface, MCP, and buildability.
11. Generate the final dataset and HTML case study.
12. Run final integrity checks before submission.

## Required Research Record

Each app must contain at least:

- `id`
- `app_name`
- `category`
- `description`
- `auth_methods`
- `credential_access`
- `credential_access_reason`
- `api_type`
- `api_surface_breadth`
- `mcp_status`
- `mcp_evidence`
- `buildability`
- `main_blocker`
- `evidence`
- `confidence`
- `research_notes`
- `last_verified_at`
- `verification_status`

Evidence should include URL, source type, claim supported, and preferably a short source note.

## Definitions

### Self-serve

A developer can obtain usable credentials through a documented signup/developer flow without mandatory sales outreach, partnership approval, or an unavoidable paid enterprise gate. Free or trial access counts when it permits meaningful development.

### Gated

Credential access requires payment, admin approval, partner approval, contact-sales, enterprise enablement, application review, or another meaningful external gate.

If access varies by plan or use case, record the nuance rather than forcing a binary answer.

### Buildability

- `READY`: sufficiently documented and accessible to build an agent toolkit now.
- `BUILDABLE_WITH_CAVEAT`: possible now, but meaningful limitations exist.
- `GATED`: technically buildable but access is blocked by credential/business gating.
- `BLOCKED`: major technical/documentation limitation prevents a practical toolkit.
- `UNKNOWN`: insufficient evidence after research.

## Scope

### In Scope

- The exact 100 apps supplied in the assignment.
- Official developer documentation as the primary evidence source.
- Secondary evidence only when useful for MCP/discovery or resolving ambiguity.
- Agent-driven web research.
- Structured dataset.
- Automated evidence/consistency checks.
- Sample-based human verification.
- Aggregate analysis.
- HTML case study.
- Runnable research pipeline and README.

### Out of Scope

- Creating paid accounts merely to unlock gated APIs.
- Pretending an MCP exists without evidence.
- Exhaustively cataloguing every endpoint.
- Building production Composio toolkits for all 100 apps.
- Claiming complete accuracy from automated extraction alone.
- Replacing missing evidence with model assumptions.
- Spending excessive time on apps where authoritative documentation clearly establishes the blocker.

## Success Criteria

- All 100 apps have a research record.
- Every substantive field has evidence or an explicit unknown/unverified state.
- The pipeline can be rerun from the repository.
- Verification is measurable and reproducible.
- First-pass and final accuracy are reported honestly.
- The case study clearly shows findings, patterns, agent workflow, verification, hits/misses, and links to the runnable implementation.
- No unsupported claims are presented as facts.
