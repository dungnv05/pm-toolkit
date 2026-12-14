---
name: status-health-reporting
description: Produces executive-ready weekly RAG status reports, milestone burn-up and burn-down interpretations, steering-committee health digests, and decision-oriented blocker escalations. Use when reporting project health to sponsors, PMOs, or steering committees on a regular cadence. Do not use when stakeholder-alignment-comms or hou-ren-so-reporting is a better fit.
license: MIT
metadata:
  pack: pjm
  roles:
    - pjm
  version: "1.0.0"
---

# Status & Health Reporting

## Purpose

Give sponsors, PMOs, and steering committees an honest, scannable picture of project health in under two minutes. Pair objective RAG (Red/Amber/Green) indicators with milestone burn-up trends, variance explanations, and explicit executive decisions needed to unblock delivery.

## When to Use

- Publishing weekly or bi-weekly project status reports with RAG ratings across Scope, Schedule, Budget, and Quality.
- Preparing steering-committee health digests that synthesize milestone burn-up/burn-down progress and forecast variance.
- Escalating executive-level blockers or resource trade-offs that require sponsor intervention.
- Do **not** use when designing stakeholder maps or difficult interpersonal comms (`stakeholder-alignment-comms` is a better fit) or sending daily cross-border BrSE Hou-Ren-So updates and bilingual minutes (`hou-ren-so-reporting` is a better fit).

## Inputs

- **Required**: Reporting period, overall and per-dimension RAG ratings, milestone progress/burn-up data, key accomplishments, and active blockers/risks.
- **Optional**: Prior period RAG (for trend arrows), approved CRs, budget burn vs. plan, and upcoming steering decisions.

## Step-by-Step Workflow

1. **Assign honest RAG ratings with trend arrows**: Rate Overall, Scope, Schedule, Budget, and Quality (`Green`, `Amber`, `Red`) plus trend (`Up`, `Flat`, `Down`). Any `Amber` or `Red` must include a concrete path-to-green.
2. **Lead with a 3-line Executive Summary**: State headline health, top win, and the #1 risk or decision needed right at the top.
3. **Report milestone burn-up and variance**: Compare planned vs. actual completion (points, stories, or work packages) and call out scope creep or velocity drift clearly.
4. **Separate Accomplishments, Next-Period Plan, and Escalations**: Keep completed outcomes factual, list top 3 priorities for next period, and isolate blockers requiring sponsor action.
5. **Surface top 3 RAID items only**: Summarize only the highest-exposure risks/issues/dependencies with owners and target resolution dates.
6. **Verify against the Quality Checklist**: Confirm zero "watermelon" (green outside, red inside) reporting, clear path-to-green, and zero sensitive data or local paths.

## Output Template

```markdown
# Project Health Report: <Project Name> — Week of YYYY-MM-DD

- **PjM Owner**: <Role / Name> | **Overall RAG**: Amber (Trend: Flat) | **Target Go-Live**: YYYY-MM-DD

## 1. Executive Summary (TL;DR)
- **Headline**: <1 sentence on overall delivery health and primary driver>
- **Key Win**: <Most significant milestone or deliverable completed this period>
- **Executive Action Needed**: <None / Approve CR-003 by YYYY-MM-DD to hold Go-Live>

## 2. RAG Scorecard
| Dimension | Status | Trend | Variance / Path to Green |
|---|---|---|---|
| **Scope** | Green | Flat | Baseline locked; 1 CR in review |
| **Schedule** | Amber | Down | +3d slip on API integration; recovery via parallel QA |
| **Budget / Effort** | Green | Flat | 48% burned vs. 50% planned |
| **Quality** | Green | Up | 0 Critical defects; 84% automated pass rate |

## 3. Milestone & Burn-Up Summary
| Milestone | Baseline Date | Forecast Date | Progress | Status |
|---|---|---|---|---|
| M1: Core Build | YYYY-MM-DD | YYYY-MM-DD | 85% (34/40 pts) | On Track |
| M2: UAT Exit | YYYY-MM-DD | YYYY-MM-DD (+3d) | 10% | At Risk |
- **Burn-Up Note**: <Scope grew +4 pts via CR-002; P50 forecast lands within 3d of baseline.>

## 4. Key Accomplishments & Next-Period Focus
- **Completed This Period**: <Outcome 1>; <Outcome 2>
- **Planned Next Period**: <Priority 1>; <Priority 2>; <Priority 3>

## 5. Top Escalations & RAID Watchlist
| ID | Type | Summary & Impact | Owner | Action / Decision Needed | Due |
|---|---|---|---|---|---|
| I-02 | Issue | <Blocker summary> | <Role> | <Specific sponsor/team unblock> | YYYY-MM-DD |
| R-01 | Risk | <Top risk summary> | <Role> | <Active mitigation step> | YYYY-MM-DD |
| D-01 | Dependency | <External handoff summary> | <Role> | <Confirm delivery date> | YYYY-MM-DD |

## 6. RAG Rating Criteria (Reference)
| Rating | Schedule / Scope / Budget Definition | Required Action |
|---|---|---|
| **Green** | Within baseline tolerance (<5% variance); no unmitigated blockers | Continue standard cadence |
| **Amber** | Variance >5% or critical-path risk; recoverable within team authority | Publish path-to-green with owner |
| **Red** | Missed milestone or unrecoverable variance without trade-off | Immediate steering escalation + CR |

## 7. Distribution & Next Cadence
- **Audience**: <Executive Sponsor, PMO, Delivery Leads>
- **Next Report Due**: <YYYY-MM-DD>
```

## Quality Checklist

- [ ] Every `Amber` or `Red` dimension includes a concrete variance explanation and path-to-green.
- [ ] Milestone table compares Baseline Date vs. Forecast Date honestly with burn-up context.
- [ ] Executive decisions needed are isolated at the top with owners and deadlines.
- [ ] Accomplishments report verified outcomes rather than raw task activity lists.
- [ ] No private credentials, personal emails, confidential HR notes, or local machine paths appear in the output.

## Anti-Patterns

- **Watermelon status reports**: Marking Schedule "Green" for weeks until a sudden Red slip right before launch.
- **Activity dumps**: Listing 25 minor Jira tickets instead of 3-5 milestone-level outcomes.
- **Amber without a recovery plan**: Flagging a problem without stating who is fixing it and by when.
- **Hiding scope growth**: Reporting burn-down without noting that total scope expanded mid-sprint.

## Next Skills

- `raid-risk-management`: Update full risk scores and mitigation tracking behind the report's top watchlist.
- `change-request-control`: Escalate any forecast variance that requires a formal baseline change.
- `sprint-capacity-forecasting`: Refresh P50/P85 sprint forecasts when burn-up trends diverge from plan.
- `delivery-governance-retro`: Transition from weekly health reporting to formal phase-gate sign-off at closure.
