# AI Workflow Rules

## Core Rule

You are the implementation and research engine. Do not replace explicit project decisions with your own assumptions.

## Before Every Task

1. Read `AGENTS.md`.
2. Read the relevant context files.
3. Read the current unit spec.
4. Inspect existing implementation before changing it.
5. State internally what the unit must produce and what it must not change.

## Research Rules

1. Prefer official developer documentation.
2. Search broadly enough to find the actual credential/API documentation.
3. Do not stop at the marketing homepage.
4. For authentication, find the actual auth documentation.
5. For self-serve status, find the actual credential/signup/application path.
6. For API breadth, use the API reference/overview rather than guessing from product features.
7. Search separately for MCP/agent integrations.
8. If evidence is weak, return `UNKNOWN` rather than guessing.
9. Record evidence URLs while researching, not afterward.
10. Keep first-pass research immutable.

## Scope Rules

- Work on one implementation unit at a time.
- Do not refactor unrelated code.
- Do not introduce infrastructure without a demonstrated need.
- Do not create production-scale complexity for a take-home assignment.
- Do not spend disproportionate effort on one app when evidence is sufficient to classify it.
- Do not fabricate credentials or attempt to bypass gates.

## Verification Rules

Every batch must pass:

- schema validation
- completeness check
- evidence presence check
- duplicate check
- contradiction/confidence check

The verification stage must independently challenge the first-pass result.

The human verification sample must include a mixture of:

- apparently easy/self-serve apps
- gated apps
- ambiguous apps
- different categories
- different auth patterns
- at least some apps with MCP claims

Record both correct and incorrect cases.

## Accuracy Rules

Report field-level and/or record-level accuracy with a clearly stated denominator.

Do not choose a sample or metric that makes the system look better without disclosure.

Preserve:

- first-pass answer
- verified answer
- correctness
- correction
- evidence
- verification method

## When Requirements Are Missing

Do not invent requirements.

If a missing decision materially affects architecture or correctness, stop and ask the user.

If it is a minor implementation detail, choose the simplest option consistent with the context and document the decision.

## Documentation Rules

When behavior or architecture changes:

1. update the relevant context/spec file;
2. update progress tracker;
3. add/update tests;
4. only then continue.

## Completion Rules

A unit is complete only when:

- implementation exists;
- tests/checks pass;
- output is inspectable;
- scope is respected;
- progress tracker is updated;
- known limitations are documented.
