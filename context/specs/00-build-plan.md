# Build Plan

## Unit 01 — Project Foundation

### Goal
Create the repository structure, context system, configuration, dependencies, and canonical 100-app input.

### Verify
- [ ] Repository structure exists.
- [ ] All 100 apps are present exactly once.
- [ ] App names/categories match the assignment.
- [ ] Context files are readable by the agent.

## Unit 02 — Research Schema and Evidence Model

### Goal
Implement typed schemas for app research, evidence, confidence, and verification.

### Verify
- [ ] Invalid enum values fail validation.
- [ ] Evidence is structurally represented.
- [ ] Missing evidence can be detected.
- [ ] Serialization/deserialization works.

## Unit 03 — Research Agent

### Goal
Implement agent-driven research for one app and then batch execution for all 100.

### Design
Research authoritative docs first, then extract normalized fields.

### Verify
- [ ] One-app research works.
- [ ] Batch execution works.
- [ ] Failures do not stop the entire batch.
- [ ] Evidence URLs are captured.
- [ ] First-pass results are immutable after completion.

## Unit 04 — Automated Validation and Verification

### Goal
Challenge the first-pass results with independent evidence checks and consistency rules.

### Verify
- [ ] Completeness is checked.
- [ ] Evidence presence is checked.
- [ ] Contradictions are flagged.
- [ ] Verification output records pass/fail and reasons.
- [ ] First-pass data remains preserved.

## Unit 05 — Human Verification Sample

### Goal
Create a defensible sample of apps for manual verification and record hits/misses.

### Verify
- [ ] Sample selection is documented.
- [ ] Multiple categories/auth/access patterns are represented.
- [ ] Human findings are recorded against first-pass results.
- [ ] Corrections are traceable.
- [ ] Accuracy is computed before and after correction.

## Unit 06 — Pattern Analysis

### Goal
Analyze the 100-app dataset and identify actionable clusters and patterns.

### Required Questions
- Which auth methods dominate?
- What proportion is self-serve vs gated?
- Which categories are easiest to build for?
- Which categories have the most gating?
- What are the most common blockers?
- How often is MCP already available?
- Where are the easiest toolkit opportunities?
- Which apps require outreach/partnership?
- Where does uncertainty remain?

### Verify
- [ ] Metrics reconcile with the 100-app dataset.
- [ ] No unsupported conclusions.
- [ ] Patterns are based on explicit counts/percentages.
- [ ] Important caveats are visible.

## Unit 07 — HTML Case Study

### Goal
Generate the final single-page case study.

### Required Sections
1. Executive headline/findings
2. Key metrics
3. Pattern analysis
4. Agent architecture/workflow
5. Verification methodology
6. Accuracy before/after
7. Hits and misses
8. 100-app matrix
9. Methodology/limitations
10. Source/repo/runnable links

### Verify
- [ ] Works as a standalone HTML file.
- [ ] Readable in ~2 minutes at the top level.
- [ ] Full 100-app matrix is accessible.
- [ ] Evidence links work.
- [ ] Findings are derived from final data.
- [ ] Verification is visible.
- [ ] No unsupported marketing claims.

## Unit 08 — Final Audit and Deployment

### Goal
Perform a submission-quality audit and deploy.

### Verify
- [ ] All 100 apps accounted for.
- [ ] All required fields populated or explicitly unknown.
- [ ] Evidence exists for substantive claims.
- [ ] Verification metrics are reproducible.
- [ ] README explains how to run.
- [ ] Repository is clean.
- [ ] Live HTML link works.
- [ ] No secrets committed.
- [ ] Final case study links to source repo and runnable trigger.
