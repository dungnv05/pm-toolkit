---
name: cross-team-dependency-map
description: Maps multi-team dependency graphs, interface freeze dates, upstream and downstream contract owners, and critical-path de-risking plans. Use when coordinating multi-team technical programs, sequencing cross-service handoffs, or untangling critical-path blockers. Do not use when raid-risk-management or project-charter-wbs is a better fit.
license: MIT
metadata:
  pack: tpm
  roles:
    - tpm
  version: "1.0.0"
---

# Cross-Team Dependency Map

## Purpose

Make every cross-team technical handoff visible, owned, and verifiable before teams collide mid-sprint. Build a dependency graph with explicit upstream/downstream contract owners, interface freeze dates, integration milestones, and critical-path de-risking plans so multi-team programs ship without surprise stalls.

## When to Use

- Planning a multi-team technical program where 2+ engineering teams share APIs, schemas, SDKs, or infrastructure milestones.
- Establishing interface freeze dates, stub/contract-testing checkpoints, and integration handoff dates across teams.
- Identifying the critical path and designing decoupling or parallelization options to absorb upstream delays.
- Do **not** use when tracking general project risks, assumptions, and non-technical issues (`raid-risk-management` is a better fit) or building a single-team project charter and WBS (`project-charter-wbs` is a better fit).

## Inputs

- **Required**: Participating engineering teams, program milestones/target dates, and known technical deliverables or RFCs.
- **Optional**: Team sprint calendars, API/schema specifications, current backlog statuses, and known staffing or freeze constraints.

## Step-by-Step Workflow

1. **Inventory all cross-team handoffs**: List every interface, schema, library, infra provision, or data pipeline where Team B depends on Team A.
2. **Assign contract owners and artifacts**: Name one upstream owner, one downstream owner, and the exact verifiable handoff artifact (e.g., OpenAPI spec, staging endpoint, Terraform module) for each edge.
3. **Set interface freeze and integration dates**: Define the contract-freeze date (when mocks/stubs unlock parallel work) separately from the live integration date.
4. **Compute the critical path and float**: Trace the longest chain of blocking dependencies to the target launch date and highlight zero-float edges.
5. **Design de-risking and decoupling actions**: For every high-risk or zero-float dependency, specify a fallback (mock/stub, feature flag, adapter layer, or scope decoupling) and escalation trigger.
6. **Establish a dependency sync cadence**: Define how owners report status changes (Green/Amber/Red) and the escalation threshold for slipped freeze dates.
7. **Verify against the Quality Checklist**: Confirm no orphan edges, all dates are realistic, and no sensitive credentials, PII, or local paths appear.

## Output Template

```markdown
# Cross-Team Dependency Map: <Program Name>

- **TPM Owner**: <Role / Name> | **Target Milestone**: YYYY-MM-DD | **Last Updated**: YYYY-MM-DD

## 1. Dependency Graph Overview
```text
[Platform Infra] --(DEP-01: Auth Token v2)--> [Core API] --(DEP-02: Checkout API)--> [Web / Mobile]
                                                  |
                                        (DEP-03: Event Schema)
                                                  v
                                            [Data Pipeline]
```

## 2. Cross-Team Dependency Register
| ID | Upstream Team (Owner) | Downstream Team (Owner) | Handoff Artifact / Contract | Interface Freeze | Integration Ready | Float | Status |
|---|---|---|---|---|---|---|---|
| DEP-01 | Platform (Lead A) | Core API (Lead B) | Auth Token v2 spec + staging endpoint | YYYY-MM-DD | YYYY-MM-DD | 0d | Amber |
| DEP-02 | Core API (Lead B) | Web/Mobile (Lead C) | OpenAPI v1.2 + mock server | YYYY-MM-DD | YYYY-MM-DD | 3d | Green |
| DEP-03 | Core API (Lead B) | Data (Lead D) | `order.completed.v1` JSON schema | YYYY-MM-DD | YYYY-MM-DD | 5d | Green |

## 3. Critical Path & Zero-Float Chain
- **Critical Path**: `DEP-01 -> DEP-02 -> E2E Integration -> Launch` (Total duration: `<N>` weeks; Float: `0d`)
- **Primary Bottleneck**: `DEP-01` (Auth Token v2 staging availability gates Core API integration testing)

## 4. Critical-Path De-Risking & Decoupling Plan
| Dep ID | Risk / Failure Mode | Decoupling / Parallelization Strategy | Escalation Trigger | Owner |
|---|---|---|---|---|
| DEP-01 | Staging endpoint slips >3 days | Freeze JWT claim schema on YYYY-MM-DD; Core API develops against local mock | Slip >2 business days | TPM + Lead A |
| DEP-02 | Breaking payload change late | Enforce contract tests in CI before merging schema changes | Any breaking diff post-freeze | Lead B |

## 5. Governance & Sync Cadence
- **Check-In Cadence**: Twice-weekly 15-min dependency standup (Tue/Thu) focused only on Amber/Red edges.
- **Freeze Rule**: Changes to frozen contracts require written approval from both upstream and downstream owners.
- **Escalation Path**: Any zero-float edge slipping >2 days escalates to Engineering Directors within 24 hours.

## 6. Readiness & Handoff Verification Log
| Dep ID | Contract Spec Signed | Mock / Stub Published | CI Contract Test Green | Live Integration Verified |
|---|---|---|---|---|
| DEP-01 | `[x]` YYYY-MM-DD | `[x]` YYYY-MM-DD | `[ ]` Pending | `[ ]` Pending |
| DEP-02 | `[x]` YYYY-MM-DD | `[x]` YYYY-MM-DD | `[x]` YYYY-MM-DD | `[ ]` Pending |
| DEP-03 | `[x]` YYYY-MM-DD | `[ ]` N/A | `[x]` YYYY-MM-DD | `[ ]` Pending |
```

## Quality Checklist

- [ ] Every dependency edge names a single upstream owner, a single downstream owner, and a concrete verifiable artifact.
- [ ] Interface freeze dates are separated from live integration dates to enable parallel development.
- [ ] The critical path and zero-float edges are explicitly identified.
- [ ] Every critical or Amber/Red dependency has a concrete decoupling strategy and escalation trigger.
- [ ] No private credentials, internal secrets, personal contact PII, or local machine paths appear.

## Anti-Patterns

- **Team-level blame without owners**: Writing "Backend depends on Infra" without named owners or a verifiable contract artifact.
- **Waiting for full implementation**: Failing to freeze API/schema contracts early so downstream teams sit idle.
- **Static launch-day-only dates**: Tracking only final launch dates without intermediate interface freeze and integration checkpoints.
- **Hidden circular dependencies**: Allowing two teams to block each other without breaking the cycle via versioned contracts or mocks.

## Next Skills

- `execution-drift-audit`: Audit actual PRs, commits, and tickets against these dependency dates to catch silent slippage early.
- `migration-cutover-runbook`: Sequence the production cutover steps in the exact order required by this dependency graph.
- `stakeholder-alignment-comms`: Escalate Amber/Red critical-path dependencies to engineering leadership with clear options.
- `decision-log-adr`: Record any scope decoupling or interface-freeze exception decisions.
