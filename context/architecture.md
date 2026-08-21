# Architecture

## System Architecture

| Layer | Technology / Approach | Responsibility |
|---|---|---|
| Input | CSV/JSON | Fixed 100-app research set |
| Research orchestration | Python agent pipeline | Run research tasks per app |
| Web research | Search/browser tooling and official docs | Discover authoritative evidence |
| Extraction | Structured LLM output + schemas | Normalize research findings |
| Validation | Python rules + evidence checks | Detect missing/weak/inconsistent records |
| Verification | Automated cross-check + human sample | Measure and improve accuracy |
| Storage | JSON/CSV | Raw, normalized, verified results |
| Analysis | Python/pandas | Aggregates, clusters, accuracy metrics |
| Presentation | Static HTML/CSS/JS | Final case study |
| Repository | Git | Reproducible source and history |

Use the actual available tooling in the environment. Do not add unnecessary infrastructure.

## System Boundaries

- `src/input/` owns the app list and input normalization.
- `src/research/` owns discovery, evidence collection, and extraction.
- `src/validation/` owns schema checks and evidence-quality checks.
- `src/verification/` owns automated cross-checks and human verification data.
- `src/analysis/` owns aggregate statistics and pattern detection.
- `src/output/` owns dataset and HTML generation.
- `data/raw/` contains raw research artifacts.
- `data/processed/` contains normalized datasets.
- `data/verification/` contains verification records.
- `context/` contains project instructions and specifications.
- `tests/` contains deterministic tests.

Keep research logic separate from presentation logic.

## Research Strategy

Use a two-stage approach:

### Stage A: Discovery

Find authoritative developer documentation for:

- authentication
- getting credentials
- API reference
- API overview/limits
- MCP or official agent tooling

Prefer official sources. Record the exact URLs used.

### Stage B: Structured Extraction

Convert evidence into the normalized research schema.

The model must distinguish:

- explicitly documented fact
- strong inference
- unresolved/unknown

Only explicitly supported facts should be stated as facts.

## Verification Architecture

Verification must happen at multiple levels:

1. Schema validation: required fields and allowed values.
2. Evidence validation: each claim maps to one or more sources.
3. Cross-source consistency: detect contradictory evidence.
4. Independent re-check: re-research a subset without blindly trusting the original answer.
5. Human verification: manually inspect a representative sample.
6. Correction pass: update incorrect records.
7. Recompute metrics.

Maintain immutable first-pass results so accuracy improvement can be demonstrated.

## Data Flow

`apps.csv`
→ discovery
→ evidence records
→ first-pass research
→ validation
→ independent verification
→ human verification
→ corrected research
→ aggregate analysis
→ HTML case study

## Invariants

1. Never fabricate evidence URLs.
2. Never claim an API is public merely because a website exists.
3. Never claim self-serve access without evidence for the credential path.
4. Never claim MCP availability without evidence.
5. Never overwrite first-pass results; preserve them for accuracy comparison.
6. Every final factual claim must be traceable to evidence.
7. Unknown is a valid result.
8. Do not use a secondary source to override an authoritative official source without explicitly documenting the conflict.
9. Do not treat an SDK, webhook, CLI, or MCP as equivalent to a public REST/GraphQL API unless the record explicitly distinguishes them.
10. Do not hide failures or ambiguous apps from the final case study.
