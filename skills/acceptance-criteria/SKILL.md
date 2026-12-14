---
name: acceptance-criteria
description: Writes testable, unambiguous acceptance criteria with Given/When/Then scenarios, machine-verifiable vs judgment checks, negative/boundary/edge-case matrices, manual vs automation test mapping, and Definition of Done. Use when refining a user story, turning requirements into QA-ready checks, auditing missing edge cases, or defining milestone exit criteria. Do not use when user-story-slicing or offshore-qa-uat-bridge is a better fit.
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

# Acceptance Criteria

## Purpose

Upgrade rough feature requests or legacy prompt snippets into crisp, testable acceptance criteria that engineering, QA, and stakeholders can verify without interpretation disputes. Separates machine-verifiable checks from human-judgment checks, maps negative and boundary edge cases, and links each criterion to manual or automated verification and a clear Definition of Done (DoD).

## When to Use

- Refining a scoped user story, PRD requirement, or milestone deliverable into testable pass/fail criteria.
- Writing Given/When/Then (GWT) scenarios for happy paths, error handling, and boundary conditions.
- Auditing an existing story for missing edge cases (auth, permissions, empty states, API failures, concurrency, locale).
- Mapping acceptance criteria to manual vs automated test coverage and establishing a Definition of Done.
- Do **not** use when splitting large epics into vertical INVEST stories (`user-story-slicing` is a better fit) or when coordinating offshore QA defect triage and client UAT sign-off ceremonies (`offshore-qa-uat-bridge` is a better fit).

## Inputs

- **Required**: User story or requirement statement, target user role(s), and expected business or system behavior.
- **Optional**: UI/API specs, existing error codes, non-functional limits (latency, rate limits, permissions), and automation framework constraints.

## Step-by-Step Workflow

1. **Confirm story scope and actors**: Restate the story or deliverable in one line, naming the actor, action, and expected outcome. Flag any ambiguous terms ("fast", "user-friendly", "valid") and replace them with measurable thresholds.
2. **Draft Given/When/Then (GWT) scenarios**: Write 3-6 focused scenarios covering the primary happy path and key alternate flows. Keep each scenario atomic (one trigger, observable outcome).
3. **Classify Machine vs Judgment ACs**: Tag every criterion as either `machine` (deterministic pass/fail via unit, API, E2E test, or schema check) or `judgment` (requires human review such as UX clarity, copy tone, or accessibility walkthrough).
4. **Build the Negative, Boundary & Edge-Case Matrix**: Explicitly check invalid inputs, permission/auth failures, empty/zero/max-length boundaries, network/API timeouts, duplicate submissions, and locale/timezone edge cases.
5. **Map test verification (Manual vs Automation)**: Assign each criterion a verification layer (`Unit`, `API/Integration`, `E2E Automated`, or `Manual Exploratory`) so QA and engineers know what to automate first.
6. **Attach a concrete Definition of Done (DoD)**: List objective exit checks (tests passing, observability/error logging, docs/flags updated, zero P0/P1 defects) required before marking the item complete.
7. **Verify against the Quality Checklist**: Ensure every criterion is independently verifiable and free of implementation-locking jargon unless explicitly required.

## Output Template

```markdown
# Acceptance Criteria: <Story / Deliverable Title>

- **Story / Ticket ID**: <ID>
- **Owner**: <Role / Name>
- **Actor**: <Primary User / System Role>
- **Goal**: <One-line outcome statement>

## 1. Core Scenarios (Given / When / Then)
- **AC-1 (`machine`) — <Happy Path Title>**
  - **Given** <initial state and preconditions>
  - **When** <single user or system action>
  - **Then** <observable, measurable outcome>
- **AC-2 (`machine`) — <Alternate Flow Title>**
  - **Given** <precondition>
  - **When** <action>
  - **Then** <observable outcome>
- **AC-3 (`judgment`) — <UX / Copy / Clarity Check>**
  - **Given** <context>
  - **When** <user views or interacts>
  - **Then** <clear reviewable standard>

## 2. Negative, Boundary & Edge-Case Matrix
| ID | Category | Condition / Input | Expected Behavior | AC Type | Test Layer |
|---|---|---|---|---|---|
| EC-1 | Negative | Invalid format or missing required field | Inline validation error; request blocked | `machine` | Unit / API |
| EC-2 | Auth / Permission | Unauthorized role invokes action | HTTP 403 / access denied state; no state change | `machine` | API |
| EC-3 | Boundary | Empty list (0 items) or max length limit | Graceful empty state / strict cap enforced | `machine` | Unit / E2E |
| EC-4 | Failure / Retry | Downstream API timeout or 5xx error | Safe error message; idempotent retry without duplicates | `machine` | Integration |
| EC-5 | Usability | Mobile viewport or keyboard-only navigation | Focus order intact; primary CTA reachable | `judgment` | Manual |

## 3. Verification & Automation Mapping
- **Automate (CI Gate)**: AC-1, AC-2, EC-1, EC-2, EC-3, EC-4
- **Manual Verification**: AC-3, EC-5

## 4. Definition of Done (DoD)
- [ ] All `machine` ACs and edge cases pass in automated CI suites.
- [ ] All `judgment` ACs reviewed and signed off by Product / Design / QA.
- [ ] Error states, telemetry/logging, and feature flags (if applicable) verified.
- [ ] Zero open blocker/critical defects linked to this story.
```

## Quality Checklist

- [ ] Every criterion is testable with an unambiguous pass/fail outcome (no vague adjectives like "fast" or "intuitive").
- [ ] Each AC is explicitly tagged as `machine` or `judgment`.
- [ ] Negative, permission, boundary, and failure edge cases are covered in the matrix.
- [ ] Every criterion is mapped to a concrete verification layer (Unit, API, E2E Automated, or Manual).
- [ ] Definition of Done includes objective exit criteria beyond "code merged".
- [ ] No private credentials, personal emails, or local machine paths appear in the output.

## Anti-Patterns

- **Implementation-coupled ACs**: Specifying internal database column names or CSS classes instead of observable behavior.
- **Happy-path-only criteria**: Omitting validation failures, permission checks, and API error handling.
- **Unmeasurable adjectives**: Writing "page loads quickly" instead of "p95 render under 1.5s on standard profile".
- **Bundling multiple stories**: Stuffing 20 unrelated ACs into one ticket instead of slicing first with `user-story-slicing`.

## Next Skills

- `user-story-slicing`: Split an oversized story if it requires more than 6-8 core ACs (PM track).
- `offshore-qa-uat-bridge`: Hand off finalized ACs to align offshore QA evidence and client UAT sign-off (BrSE track).
- `delivery-governance-retro`: Use DoD completion rates to review quality trends in retrospectives (PjM track).
- `migration-cutover-runbook`: Incorporate operational readiness ACs into cutover go/no-go gates (TPM track).
