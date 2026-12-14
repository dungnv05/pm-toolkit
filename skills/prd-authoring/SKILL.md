---
name: prd-authoring
description: Authors a lean, evidence-backed 12-section Product Requirements Document (PRD) covering problem, evidence, personas, user flows, scope, non-goals, success and guardrail metrics, and rollout risks. Use when translating a validated opportunity into an engineering- and design-ready product spec. Do not use when stakeholder-discovery, user-story-slicing, or rfc-technical-scoping is a better fit.
license: MIT
metadata:
  pack: pm
  roles:
    - pm
  version: "1.0.0"
---

# PRD Authoring

## Purpose

Create a lean, decision-complete 12-section Product Requirements Document that aligns product, design, engineering, and QA on *what* to build and *why* without dictating low-level system architecture. Every requirement is anchored in user evidence, explicit non-goals, measurable success/guardrail metrics, and rollout risk mitigations.

## When to Use

- Moving a validated opportunity or strategic bet from discovery into design and engineering scoping.
- Documenting problem framing, user personas, end-to-end flows, functional/non-functional scope, and launch criteria in one canonical artifact.
- Aligning cross-functional leads on explicit non-goals and success metrics before slicing backlog stories.
- Do **not** use when running initial sponsor alignment (`stakeholder-discovery` is a better fit), splitting epics into sprint stories (`user-story-slicing` is a better fit), or designing backend system architecture (`rfc-technical-scoping` is a better fit).

## Inputs

- **Required**: Validated problem statement and supporting evidence (research, metrics, or tickets), target persona(s), desired business/user outcome, and target release window.
- **Optional**: Opportunity discovery summary, design mocks or wireframes, known platform constraints, and legal/compliance requirements.

## Step-by-Step Workflow

1. **Anchor problem, evidence, and goals**: Write a crisp problem statement backed by quantitative baseline data and qualitative user evidence, then define 2-4 measurable goals.
2. **Define personas and end-to-end user flows**: Name the primary and secondary personas and walk through the happy path, empty states, error states, and permission boundaries.
3. **Specify functional requirements and explicit non-goals**: Group requirements by priority (P0 must-have, P1 should-have) with observable behavior. Pair them with concrete non-goals so scope creep is blocked early.
4. **Capture non-functional requirements and dependencies**: State latency, reliability, security, privacy, accessibility, and localization expectations alongside upstream/downstream team dependencies.
5. **Define success metrics, guardrails, and rollout plan**: Specify primary success metrics (baseline -> target), guardrail counter-metrics, phased rollout stages, and key rollout risks with mitigations.
6. **Verify against the Quality Checklist**: Confirm all 12 sections are complete, testable, free of solution-architecture overreach, and free of sensitive data.

## Output Template

```markdown
# PRD: <Feature / Initiative Name>

- **Owner**: <PM Role / Name> | **Status**: Draft / In Review / Approved | **Updated**: YYYY-MM-DD

## 1. Executive Summary
<2-3 sentences: what we are building, for whom, and expected impact.>

## 2. Problem Statement & Evidence
- **Problem**: <User pain and operational/business impact>
- **Evidence**: <Metrics, interview counts, support volume, or experiment results>

## 3. Target Personas & Use Cases
- **Primary Persona**: <Role, context, core job-to-be-done>
- **Secondary Persona**: <Role and interaction boundary>

## 4. Goals & Success Metrics
| Metric Type | Metric | Baseline | Target | Timeframe |
|---|---|---|---|---|
| Primary | <Outcome metric> | <Current> | <Goal> | <e.g., 30d post-launch> |
| Guardrail | <Counter-metric> | <Current> | <Threshold> | <Ongoing> |

## 5. Explicit Non-Goals (Out of Scope)
- <Non-goal 1 and why it is excluded from this release>
- <Non-goal 2 and why it is excluded from this release>

## 6. User Flows & Edge Cases
- **Happy Path**: <Step-by-step user journey>
- **Edge / Error States**: <Empty state, partial failure, retry, permission denied>

## 7. Functional Requirements
| ID | Priority | Requirement | Observable Outcome |
|---|---|---|---|
| FR-1 | P0 | <Behavior> | <Testable user-visible result> |
| FR-2 | P1 | <Behavior> | <Testable user-visible result> |

## 8. Non-Functional Requirements
- **Performance / Reliability**: <Latency, throughput, uptime expectations>
- **Security / Privacy / Accessibility**: <Auth, data retention, WCAG, locale rules>

## 9. Dependencies & Constraints
- <Upstream/downstream teams, APIs, legal, or vendor dependencies>

## 10. Rollout Plan & Launch Readiness
- **Rollout Stages**: <Internal dogfood -> 10% beta -> 100% GA>
- **Rollback Trigger**: <Condition that halts or reverses rollout>

## 11. Risks & Mitigations
| Risk | Likelihood / Impact | Mitigation | Owner |
|---|---|---|---|
| <Risk 1> | Med / High | <Preventive or fallback action> | <Role> |

## 12. Open Questions & Decisions
| ID | Question / Decision | Owner | Due Date | Status |
|---|---|---|---|---|
| Q1 | <Open question> | <Role> | YYYY-MM-DD | Open / Resolved |
```

## Quality Checklist

- [ ] All 12 PRD sections are present, concise, and backed by concrete evidence rather than opinions.
- [ ] Functional requirements describe observable user behavior without dictating internal code design.
- [ ] Explicit non-goals, edge/error states, and guardrail metrics are documented.
- [ ] Rollout stages, rollback triggers, and open-question owners are clearly assigned.
- [ ] No private credentials, personal emails, or local machine paths appear in the output.

## Anti-Patterns

- **Specifying implementation instead of behavior**: Dictating database schemas or class names in a PRD instead of letting engineering author an RFC.
- **Vague requirements**: Writing "fast," "intuitive," or "seamless" without measurable thresholds or observable states.
- **Missing non-goals and error states**: Covering only the happy path and leaving scope boundaries implicit.
- **Metric-free launch**: Shipping a feature with no baseline, target, or guardrail counter-metric.

## Next Skills

- `user-story-slicing`: Break the approved PRD into vertical INVEST stories and a walking-skeleton story map.
- `acceptance-criteria`: Write Given/When/Then acceptance criteria for high-risk P0 requirements.
- `rfc-technical-scoping`: Hand off to engineering/TPM for architecture and NFR scoping.
- `gtm-release-readiness`: Prepare launch tiering, release notes, and enablement once scope is locked.
