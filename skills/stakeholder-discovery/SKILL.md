---
name: stakeholder-discovery
description: Produces a structured discovery brief that maps stakeholders, problem framing, assumptions, constraints, edge cases, and non-goals before delivery starts. Use when kicking off a new initiative, onboarding onto an ambiguous request, mapping decision authority and incentives, or surfacing hidden scope boundaries. Do not use when opportunity-discovery or prd-authoring is a better fit.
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

# Stakeholder Discovery

## Purpose

Eliminate early-stage ambiguity by capturing who has decision authority, what problem is actually being solved, which assumptions and constraints bound the work, and what is explicitly out of scope. This creates a single shared baseline before product, engineering, or delivery teams commit effort.

## When to Use

- Starting a new project, feature, client engagement, or cross-team program with an unclear brief.
- Aligning sponsors, domain owners, and delivery leads on problem framing, constraints, and non-goals.
- Surfacing conflicting incentives, hidden edge cases, and unvalidated assumptions before writing specs or charters.
- Do **not** use when synthesizing user research into opportunity solution trees (`opportunity-discovery` is a better fit) or when authoring a full Product Requirements Document (`prd-authoring` is a better fit).

## Inputs

- **Required**: Initial request, charter draft, or problem statement; list of known teams or roles involved; target timeline or business driver.
- **Optional**: Prior meeting notes, existing system constraints, regulatory/compliance rules, budget ceilings, or past incident/feedback summaries.

## Step-by-Step Workflow

1. **Frame the problem and desired outcome**: Separate the root problem from any pre-baked solution. Write a 2-3 sentence problem statement naming who is affected, what is broken or missing, and what measurable change defines success.
2. **Map stakeholders and decision authority**: List every affected group, their primary incentive, their decision role (Approver, Contributor, Informed), and potential alignment risks or blockers.
3. **Surface assumptions and constraints**: Distinguish hard constraints (deadlines, legal rules, platform limits, budget) from testable assumptions (user behavior, vendor readiness, data quality). Assign an owner and validation method to each high-risk assumption.
4. **Enumerate edge cases and explicit non-goals**: Capture boundary conditions, failure modes, and locale/role/scale edge cases early. Write concrete non-goals so teams know what will not be built in this phase.
5. **Compile open questions and next actions**: List blocking unknowns with a single named owner and a target resolution date. Never silently guess past a blocking ambiguity.
6. **Verify against the Quality Checklist**: Confirm that every stakeholder, assumption, and open question is concrete, neutral, and traceable before sharing.

## Output Template

```markdown
# Stakeholder Discovery Brief: <Initiative Name>

- **Owner**: <Role / Name>
- **Status**: Draft | In Review | Baselined
- **Last Updated**: YYYY-MM-DD

## Problem Statement & Desired Outcome
- **Problem**: <Who is affected, what is failing, and why it matters now>
- **Desired Outcome**: <Measurable target state>
- **Success Signals**: <2-4 observable indicators>

## Stakeholder Map
| Stakeholder / Group | Role | Primary Incentive | Decision Authority | Alignment Risk |
|---|---|---|---|---|
| <Group A> | <Sponsor / Lead> | <Goal or KPI> | Approver / Contributor / Informed | Low / Med / High - <reason> |

## Constraints (Non-Negotiable)
- **Timeline**: <Hard date or milestone and why>
- **Technical / Platform**: <Legacy dependencies, SLAs, or security rules>
- **Budget / Compliance**: <Resource cap or policy boundary>

## Key Assumptions & Validation Plan
| ID | Assumption | Risk if Wrong | Validation Method | Owner | Target Date |
|---|---|---|---|---|---|
| A1 | <Testable statement> | High / Med / Low | <Interview / spike / data check> | <Role> | YYYY-MM-DD |

## Edge Cases & Boundary Conditions
- <Edge case 1: e.g., empty state, partial failure, permission boundary>
- <Edge case 2: e.g., timezone/locale, high volume, legacy data migration>

## Explicit Non-Goals (Out of Scope)
- <Non-goal 1 and rationale>
- <Non-goal 2 and rationale>

## Open Questions
| ID | Question | Impact if Unresolved | Owner | Due Date |
|---|---|---|---|---|
| Q1 | <Specific closed or bounded question> | <Scope / schedule impact> | <Role> | YYYY-MM-DD |
```

## Quality Checklist

- [ ] Problem statement describes the problem and outcome without locking into an unvalidated solution.
- [ ] Every stakeholder has an explicit decision authority level and incentive, not just a job title.
- [ ] Hard constraints are separated from testable assumptions, and high-risk assumptions have validation owners.
- [ ] At least 3 concrete edge cases and 2 explicit non-goals are documented.
- [ ] Every open question has a single owner and a target resolution date.
- [ ] No private credentials, personal emails, or local machine paths appear in the output.

## Anti-Patterns

- **Solution-first framing**: Writing "Build feature X" instead of stating the underlying user or operational problem.
- **Hidden assumptions**: Treating guesses about capacity, APIs, or user behavior as confirmed facts.
- **Missing non-goals**: Leaving scope boundaries implicit, which invites scope creep during execution.
- **Role-less open questions**: Listing "TBD" without assigning who will resolve each question and by when.

## Next Skills

- `stakeholder-alignment-comms`: Turn the stakeholder map into a Power x Interest plan, RACI matrix, or alignment memo.
- `decision-log-adr`: Lock in key scope or governance trade-offs surfaced during discovery.
- `opportunity-discovery`: Synthesize user research into an opportunity solution tree (PM track).
- `project-charter-wbs`: Convert baselined scope and constraints into a formal charter and WBS (PjM track).
- `spec-gap-bridge`: Audit client specifications for cross-border ambiguities and locale gaps (BrSE track).
