---
name: rfc-technical-scoping
description: Structures cross-team technical RFCs and design reviews covering API and data contracts, latency/reliability/security/cost NFRs, and architecture trade-off sign-off. Use when scoping a multi-team technical change, reviewing an architecture RFC, or aligning engineering leads on system contracts and NFRs. Do not use when prd-authoring or decision-log-adr is a better fit.
license: MIT
metadata:
  pack: tpm
  roles:
    - tpm
  version: "1.0.0"
---

# RFC Technical Scoping

## Purpose

Turn ambiguous multi-team engineering proposals into reviewable, sign-off-ready technical RFCs. Define explicit system boundaries, API and data contracts, measurable non-functional requirements (latency, reliability, security, cost), and concrete architecture trade-offs so engineering leads can approve or reject with clarity before implementation starts.

## When to Use

- Scoping a cross-team architecture change, platform migration, or new shared service before coding begins.
- Reviewing a draft technical design doc to surface missing API contracts, failure modes, or NFR targets.
- Driving formal technical sign-off across backend, infrastructure, security, and data engineering leads.
- Do **not** use when defining customer problems, user stories, and product scope (`prd-authoring` is a better fit) or recording a concise standalone decision after trade-offs are already settled (`decision-log-adr` is a better fit).

## Inputs

- **Required**: Problem statement or approved PRD link, affected services/teams, proposed architecture summary, and target timeline or scale assumptions.
- **Optional**: Existing system diagrams, current SLO/cost baselines, API schemas, security/compliance constraints, and alternative designs considered.

## Step-by-Step Workflow

1. **Frame scope and non-goals**: State the technical problem, in-scope systems, explicit non-goals, and key scale assumptions (QPS, data volume, growth horizon).
2. **Define API and data contracts**: Specify interfaces, request/response schemas, versioning/backward-compatibility rules, data ownership, and consistency guarantees.
3. **Quantify NFRs**: Set concrete targets for latency (p50/p95/p99), availability/SLO, security/authZ/encryption, observability, and infrastructure cost delta.
4. **Compare architecture options**: Evaluate at least two viable options across complexity, migration risk, operational burden, and cost, then state the recommended option.
5. **Map failure modes and rollout posture**: Identify top failure scenarios, blast radius, mitigation/fallback behavior, and high-level rollout strategy.
6. **Capture open questions and sign-off table**: List blocking questions with owners and due dates, and prepare a cross-team reviewer sign-off table.
7. **Verify against the Quality Checklist**: Confirm NFRs are numeric, contracts are unambiguous, and no secrets, internal credentials, PII, or local machine paths appear.

## Output Template

```markdown
# Technical RFC: <Initiative / System Name>

- **TPM / Author**: <Role / Name> | **Status**: Draft / In Review / Approved | **Date**: YYYY-MM-DD
- **Related PRD / Epic**: <Link or ID> | **Target Sign-Off**: YYYY-MM-DD

## 1. Context, Scope & Non-Goals
- **Technical Problem**: <1-3 sentences describing the bottleneck, gap, or requirement>
- **In Scope**: <Services, pipelines, or interfaces modified>
- **Non-Goals**: <Explicitly excluded systems, refactors, or future phases>
- **Scale Assumptions**: <Peak RPS, payload size, storage growth, concurrency>

## 2. Proposed Architecture & System Contracts
- **High-Level Flow**: `<Client / Upstream> -> <Gateway / Service A> -> <Store / Queue / Service B>`
- **API & Event Contracts**:
| Interface / Topic | Producer | Consumer | Schema / Version | Compatibility Rule |
|---|---|---|---|---|
| `POST /v1/resource` | Service A | Service B | OpenAPI v1.2 | Backward-compatible additive only |
| `resource.updated.v1` | Service B | Analytics | JSON Schema v1 | At-least-once; idempotent key required |
- **Data Ownership & Consistency**: <Source-of-truth store, retention, strong vs. eventual consistency>

## 3. Non-Functional Requirements (NFRs)
| Category | Target / Budget | Measurement / Verification |
|---|---|---|
| Latency | p95 <= 120ms, p99 <= 250ms | Load test + APM histogram |
| Reliability / SLO | 99.95% availability; RPO < 5m, RTO < 15m | Synthetic probes + failover drill |
| Security & Privacy | AuthN/AuthZ enforced; TLS + encryption at rest; PII redacted in logs | Security review + SAST/DAST |
| Cost | <= +$X/month at 2x peak load | Cloud cost estimate + budget alert |

## 4. Architecture Trade-Offs & Options Considered
| Option | Summary | Pros | Cons / Risks | Verdict |
|---|---|---|---|---|
| Option A (Recommended) | <Approach A> | <Lower latency, simpler ops> | <Requires backfill> | Recommended |
| Option B | <Approach B> | <Zero schema change> | <Higher tail latency, tight coupling> | Rejected |

## 5. Failure Modes, Observability & Rollout Posture
- **Top Failure Modes**: <Dependency timeout -> circuit breaker + degraded cache>; <Queue lag -> autoscaling + DLQ alert>
- **Observability**: <Key golden signals, structured logs, dashboards, and paging alerts>
- **Rollout Strategy**: <Feature flag / canary / dual-write summary; link cutover runbook if complex>

## 6. Open Questions & Reviewer Sign-Off
- **Open Questions**: `[Q1]` <Question> (Owner: <Role>, Due: YYYY-MM-DD)
- **Sign-Off Table**:
| Reviewer Role | Area | Decision | Date | Conditions / Notes |
|---|---|---|---|---|
| Staff Engineer | Architecture | Pending / Approved | YYYY-MM-DD | <Notes> |
| Security Engineer | Security / Privacy | Pending / Approved | YYYY-MM-DD | <Notes> |
| SRE / Infra Lead | Reliability / Cost | Pending / Approved | YYYY-MM-DD | <Notes> |
```

## Quality Checklist

- [ ] Scope, non-goals, and numeric scale assumptions are stated upfront.
- [ ] Every cross-team API or event contract lists producer, consumer, schema version, and compatibility rule.
- [ ] NFRs include measurable targets for latency, reliability, security, and cost.
- [ ] At least two architecture options are compared objectively with a clear recommendation.
- [ ] No real secrets, API keys, internal hostnames/credentials, customer PII, or local machine paths appear.

## Anti-Patterns

- **Vague NFRs**: Writing "fast, scalable, and secure" instead of numeric p95/SLO/cost budgets.
- **Single-option rubber-stamp**: Presenting one design with no trade-off analysis or rejected alternatives.
- **Unowned contracts**: Leaving API versioning, idempotency, or data ownership ambiguous between teams.
- **Mixing PRD and RFC**: Filling the technical design doc with marketing positioning instead of system contracts.

## Next Skills

- `cross-team-dependency-map`: Map interface freeze dates and critical-path handoffs across the teams named in this RFC.
- `decision-log-adr`: Record the finalized architecture choice as a durable ADR once reviewers sign off.
- `migration-cutover-runbook`: Build the zero-downtime rollout and rollback runbook if the RFC involves a live migration.
- `acceptance-criteria`: Convert NFRs and contract guarantees into testable operational acceptance criteria.
