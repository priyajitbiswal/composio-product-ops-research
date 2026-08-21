# UI Context

## Goal

Create a compact, credible research case study that looks like an analyst/research product rather than a generic AI-generated landing page.

## Visual Direction

- Light, clean, analytical interface.
- Strong typography and clear hierarchy.
- Dense but readable tables.
- Minimal decoration.
- Use whitespace to separate sections.
- Avoid unnecessary gradients, animations, illustrations, and oversized hero sections.

## Information Hierarchy

The first viewport should answer:

1. What was researched?
2. What are the biggest findings?
3. How trustworthy are the results?

Recommended top structure:

- title + one-sentence thesis
- key metrics
- headline patterns
- research/agent workflow
- verification proof
- searchable/filterable 100-app matrix
- detailed methodology
- links to repo/runnable app

## Color Tokens

Use semantic tokens rather than scattered raw values:

| Token | Purpose |
|---|---|
| `--bg` | page background |
| `--surface` | cards/table surfaces |
| `--text` | primary text |
| `--muted` | secondary text |
| `--border` | borders/dividers |
| `--accent` | links/highlights |
| `--success` | positive/verified |
| `--warning` | caveat/uncertain |
| `--danger` | blocked/error |

Do not overuse status colors.

## Typography

- Use a modern sans-serif system font stack.
- Large but restrained page title.
- Compact metric numbers.
- Tables use smaller text but maintain readable line height.
- Evidence links should be visually distinct.

## Table

The 100-app table should support:

- search
- category filter
- buildability filter
- auth filter
- gating filter
- MCP filter
- expandable details or a detail panel if practical

Keep the default columns concise:

App | Category | Auth | Access | API | MCP | Verdict | Blocker | Evidence

## Case Study Principle

The reviewer should understand the result without opening the repository.

The UI must show both the final output and enough process detail to establish that the output came from a real research/verification workflow.
