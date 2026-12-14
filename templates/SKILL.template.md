---
name: skill-name-here
description: Produces a concrete deliverable for a specific workflow. Use when [trigger 1], [trigger 2], or [trigger 3]. Do not use when [conflicting sibling skill] is a better fit.
license: MIT
metadata:
  pack: core
  roles:
    - pm
    - brse
    - pjm
    - tpm
  version: "1.0.0"
---

# Skill Title

<!-- Progressive disclosure rule: keep SKILL.md <= 250 lines. Move heavy templates, scoring matrices, and worked examples into skills/<name>/references/. -->

## Purpose

State the concrete outcome this skill delivers and the problem it solves in 2-3 sentences.

## When to Use

- Trigger condition 1 (e.g., starting a new initiative or discovery cycle).
- Trigger condition 2 (e.g., aligning stakeholders on scope, risks, or trade-offs).
- Do **not** use when a conflicting sibling skill is a better fit (name the sibling skill explicitly).

## Inputs

- **Required**: Core context, artifacts, or constraints the user must provide.
- **Optional**: Supporting docs, metrics, or prior decisions that sharpen the output.

## Step-by-Step Workflow

1. **Clarify scope and context**: Confirm the goal, audience, constraints, and missing inputs.
2. **Analyze and structure**: Break down the problem using the role's standard framework.
3. **Draft the deliverable**: Populate the Output Template with concrete, verifiable details.
4. **Verify against quality checks**: Review every item in the Quality Checklist before returning.

## Output Template

```markdown
# <Deliverable Title>

- **Owner**: <Role / Name>
- **Status**: Draft | Review | Approved
- **Last Updated**: YYYY-MM-DD

## Summary
<1-3 sentences>

## Key Details
- Item 1
- Item 2

## Next Steps & Owners
| Action | Owner | Target Date |
|---|---|---|
| ... | ... | YYYY-MM-DD |
```

## Quality Checklist

- [ ] Scope, assumptions, and open questions are explicitly separated.
- [ ] Every action item has a single owner and a clear target or exit criterion.
- [ ] No private credentials, personal emails, or local machine paths appear in the output.

## Anti-Patterns

- **Vague goals without measurable criteria**: Replace subjective adjectives with testable outcomes.
- **Skipping open questions**: Surface unknowns explicitly instead of guessing silently.
- **Wall-of-text formatting**: Prefer structured tables, bullet lists, and clear headings.

## Next Skills

- `<downstream-skill-1>`: When to hand off this deliverable to the next step in the workflow.
- `<downstream-skill-2>`: Optional follow-up skill for alignment, governance, or verification.
