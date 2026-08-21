# Code Standards

## General

- Prefer small, testable functions.
- Use typed structured data models.
- Keep research, validation, analysis, and presentation concerns separate.
- Avoid hard-coded conclusions.
- Use configuration/constants for classification values.
- Make scripts deterministic where possible.
- Log enough information to reproduce failures without exposing secrets.

## Research Data

Use stable enum values for:

`buildability = READY | BUILDABLE_WITH_CAVEAT | GATED | BLOCKED | UNKNOWN`

`verification_status = UNVERIFIED | AUTO_VERIFIED | HUMAN_VERIFIED | CORRECTED`

`credential_access = SELF_SERVE | TRIAL | PAID_REQUIRED | ADMIN_REQUIRED | PARTNER_REQUIRED | CONTACT_SALES | MIXED | UNKNOWN`

Auth should be represented as a list because apps may support multiple methods.

Do not collapse nuanced evidence into a misleading binary.

## Evidence

Every evidence item should contain:

- URL
- source type
- claim/field supported
- optional source title
- optional note

Prefer canonical documentation URLs.

## LLM Output

Use strict structured output/schema validation.

If parsing fails:

1. retry with the same evidence;
2. if it still fails, mark the record for review;
3. never silently coerce malformed output into a conclusion.

## Error Handling

- Network failure: retry with bounded backoff.
- Missing documentation: mark unknown and continue.
- Conflicting sources: preserve both and flag conflict.
- Rate limits: respect them.
- Tool failure: record the failure and continue where possible.

## Testing

At minimum test:

- schema validation
- enum validation
- evidence-required rules
- duplicate-app detection
- 100-app completeness
- aggregate calculations
- accuracy calculations
- HTML generation
