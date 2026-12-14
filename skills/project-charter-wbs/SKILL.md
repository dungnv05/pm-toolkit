---
name: project-charter-wbs
description: Authors a formal Project Charter and Work Breakdown Structure (WBS) with scope baseline, milestone schedule, critical path, RACI governance, and resource allocation. Use when initiating a funded project, locking delivery baselines, or decomposing phases into owned work packages. Do not use when user-story-slicing or prioritization-roadmap is a better fit.
license: MIT
metadata:
  pack: pjm
  roles:
    - pjm
  version: "1.0.0"
---

# Project Charter & WBS

## Purpose

Establish a single, sponsor-approved delivery baseline before execution begins. Combine an executive Project Charter (objectives, scope baseline, budget, RACI) with a hierarchical Work Breakdown Structure (WBS), milestone schedule, critical path, and resource allocation plan so every work package has a clear owner and exit criterion.

## When to Use

- Kicking off a newly approved project, client SOW, or cross-functional delivery initiative.
- Decomposing high-level deliverables into measurable WBS work packages, milestones, and critical-path dependencies.
- Aligning sponsors, delivery leads, and resource managers on scope boundaries, budget envelopes, and RACI accountability.
- Do **not** use when splitting product epics into vertical sprint stories (`user-story-slicing` is a better fit) or scoring competing product bets on a roadmap (`prioritization-roadmap` is a better fit).

## Inputs

- **Required**: Project objectives, approved scope or SOW summary, target launch window, available team roles/capacity, and sponsor identity.
- **Optional**: Budget constraints, fixed external deadlines, known dependencies, and compliance/security gates.

## Step-by-Step Workflow

1. **Lock the charter and scope baseline**: State business objectives, measurable success criteria, explicit in-scope deliverables, and out-of-scope exclusions.
2. **Decompose deliverables into a 3-level WBS**: Break the project into Phases (Level 1), Deliverables (Level 2), and owned Work Packages (Level 3) with effort estimates and exit criteria.
3. **Sequence milestones and identify the critical path**: Map finish-to-start dependencies, milestone dates, and the zero-slack critical path that governs the launch date.
4. **Assign RACI and resource allocation**: Allocate named roles (not vague teams) across workstreams with realistic FTE percentages and peak-load checks.
5. **Define governance cadence and baseline change rules**: Specify steering cadence, status reporting rhythm, and the threshold that triggers formal change control.
6. **Verify against the Quality Checklist**: Confirm WBS coverage is 100% of scope, critical path is explicit, and no sensitive data or local paths appear.

## Output Template

```markdown
# Project Charter & WBS: <Project Name>

- **PjM Owner**: <Role / Name> | **Sponsor**: <Sponsor Role> | **Baseline Date**: YYYY-MM-DD

## 1. Executive Charter & Scope Baseline
- **Business Objective**: <Why this project exists and measurable outcome>
- **In-Scope Deliverables**: <Bullet list of committed outputs>
- **Explicit Out-of-Scope**: <Boundaries excluded from this baseline>
- **Budget & Timeline Envelope**: <Budget cap / Start YYYY-MM-DD -> Target Go-Live YYYY-MM-DD>

## 2. Work Breakdown Structure (WBS)
| WBS ID | Phase / Work Package | Deliverable / Exit Criterion | Owner Role | Est. Effort | Predecessor |
|---|---|---|---|---|---|
| 1.1 | Discovery & Baseline | Approved Charter & Spec Baseline | PjM / BA | 5d | None |
| 2.1 | Core Build — Module A | Code merged & QA passed | Tech Lead | 15d | 1.1 |
| 3.1 | UAT & Cutover Readiness | Client UAT sign-off & runbook | QA / PjM | 8d | 2.1 |
| 3.2 | Production Go-Live & Hypercare | Live release + 5d stabilization | Eng / Ops | 5d | 3.1 |
| 4.1 | Project Closure & Handover | SOW sign-off & retro archived | PjM | 2d | 3.2 |

## 2b. Key Assumptions & Constraints
- **Assumptions**: <Client reviews specs within 3 business days; staging env ready by M1>
- **Constraints**: <Fixed regulatory launch date; zero downtime cutover window>
- **Dependencies**: <Third-party API credentials provisioned by external vendor before WBS 2.1>
- **Critical Path Summary**: <1.1 -> 2.1 -> 3.1 -> 3.2 (Total: 33 working days, 0d float)>

## 3. Milestone Schedule & Critical Path
| Milestone | Target Date | Exit Gate | Critical Path? |
|---|---|---|---|
| M1: Baseline Sign-Off | YYYY-MM-DD | Charter + WBS approved | Yes |
| M2: Code Complete | YYYY-MM-DD | All P0 work packages done | Yes |
| M3: Go-Live | YYYY-MM-DD | UAT + Release Gate passed | Yes |

## 4. Resource Allocation & RACI
| Workstream | Role / FTE | R | A | C | I |
|---|---|---|---|---|---|
| Architecture & Build | Eng Lead (1.0 FTE) | Eng | Tech Lead | PjM | Sponsor |
| QA & UAT | QA Lead (0.8 FTE) | QA | PjM | Client | Exec |

## 5. Governance & Baseline Control
- **Cadence**: <Weekly status report, bi-weekly steering review>
- **Change Trigger**: <Any shift >5% budget, >3d critical path, or scope addition requires CR>
```

## Quality Checklist

- [ ] Scope baseline clearly separates in-scope deliverables from out-of-scope exclusions.
- [ ] Every WBS work package has a concrete exit criterion, owner role, effort estimate, and predecessor.
- [ ] Critical-path milestones are explicitly flagged with realistic dates and dependencies.
- [ ] Resource allocation uses realistic FTE capacity and assigns a single Accountable (A) per workstream.
- [ ] No private credentials, personal salaries, PII, or local machine paths appear in the output.

## Anti-Patterns

- **Activity list instead of deliverable WBS**: Listing "meetings" or "coding" instead of verifiable deliverables.
- **Hidden critical path**: Publishing milestone dates without showing which dependencies drive the launch date.
- **100% theoretical utilization**: Planning team members at 100% FTE with zero buffer for reviews, PTO, or overhead.
- **Multiple Accountables in RACI**: Assigning two "A" roles to one workstream so nobody owns the final call.

## Next Skills

- `sprint-capacity-forecasting`: Translate WBS effort and FTE allocations into realistic sprint-by-sprint capacity forecasts.
- `raid-risk-management`: Seed the initial RAID log with baseline assumptions, dependencies, and critical-path risks.
- `change-request-control`: Govern any post-baseline requests that alter charter scope, schedule, or budget.
- `status-health-reporting`: Track weekly milestone burnup and RAG health against this approved baseline.
