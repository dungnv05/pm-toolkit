---
name: eng-program-metrics
description: Tracks engineering program health using DORA metrics, delivery predictability, reliability SLOs, and quarterly tech-debt versus feature capacity allocation. Use when building an engineering leadership scorecard, diagnosing delivery bottlenecks, or rebalancing quarterly roadmap capacity. Do not use when metrics-experimentation or sprint-capacity-forecasting is a better fit.
license: MIT
metadata:
  pack: tpm
  roles:
    - tpm
  version: "1.0.0"
---

# Engineering Program Metrics

## Purpose

Give engineering leadership an objective, system-level view of delivery speed, stability, predictability, and sustainability. Track DORA metrics, reliability SLOs, say/do predictability, and quarterly tech-debt versus feature capacity allocation so teams invest in the right bottlenecks without gaming individual output metrics.

## When to Use

- Building a monthly or quarterly engineering program health scorecard for VPs, Directors, or Staff Engineers.
- Diagnosing systemic delivery bottlenecks (slow PR review, high change failure rate, or rising incident toil).
- Rebalancing quarterly engineering capacity across features, reliability/tech debt, and operational KTLO (keep-the-lights-on).
- Do **not** use when designing product KPI trees, user conversion funnels, or A/B tests (`metrics-experimentation` is a better fit) or forecasting a single team's next-sprint story-point commitment (`sprint-capacity-forecasting` is a better fit).

## Inputs

- **Required**: Reporting period, DORA telemetry (deployment frequency, lead time for changes, change failure rate, MTTR), milestone say/do data, and capacity split estimates.
- **Optional**: SLO error-budget status, P1 postmortem action closure rate, PR cycle-time breakdown, and prior-quarter baselines.

## Step-by-Step Workflow

1. **Collect team-level DORA metrics**: Aggregate Deployment Frequency, Lead Time for Changes, Change Failure Rate (CFR), and Mean Time to Restore (MTTR) at the team or program level (never per individual).
2. **Measure delivery predictability and reliability**: Compute milestone Say/Do ratio (% of committed milestones shipped on time), SLO compliance, and overdue P1 COE action items.
3. **Audit capacity allocation**: Break down actual engineering effort across `Features / Roadmap`, `Tech Debt & Platform`, and `KTLO / Incidents`, comparing actuals against target guardrails.
4. **Diagnose top 1-3 systemic bottlenecks**: Correlate speed and stability trends (e.g., rising CFR alongside shrinking tech-debt investment) to pinpoint root constraints.
5. **Recommend quarterly rebalancing actions**: Propose concrete, owner-backed interventions (e.g., CI parallelization, 20% tech-debt ring-fence, PR size limits) with target metric deltas.
6. **Verify against the Quality Checklist**: Confirm metrics are team-scoped (no individual stack-ranking), baselines/targets are shown, and no private employee PII, secrets, or local paths appear.

## Output Template

```markdown
# Engineering Program Health Scorecard: <Org / Program Name>

- **TPM Owner**: <Role / Name> | **Period**: <YYYY-QN / Month> | **Scope**: <N Teams / Services>

## 1. Executive Health Takeaway
- **Overall Health**: `Green` / `Amber` / `Red`
- **Key Insight**: <2-3 sentences linking delivery speed, stability, and capacity trade-offs>

## 2. DORA & Delivery Predictability Scorecard
| Metric | Prior Period | Current | Target | Trend | Status |
|---|---|---|---|---|---|
| Deployment Frequency | 3.2 / week | 4.1 / week | >= 5 / week | Improving | Amber |
| Lead Time for Changes | 4.8 days | 3.6 days | <= 2 days | Improving | Amber |
| Change Failure Rate (CFR) | 9.5% | 12.1% | <= 5% | Worsening | Red |
| Mean Time to Restore (MTTR) | 42 min | 28 min | <= 30 min | Improving | Green |
| Milestone Say/Do Ratio | 72% | 78% | >= 85% | Improving | Amber |
| P1 COE Action SLA Closure | 80% | 92% | >= 95% | Improving | Green |

## 3. Quarterly Capacity Allocation (Actual vs. Target)
| Category | Target % | Actual % | Variance | Health Note |
|---|---|---|---|---|
| Product Features / Roadmap | 65% | 74% | +9% | Over-indexed; deferred platform work |
| Tech Debt & Reliability | 20% | 11% | -9% | Under-invested; correlates with CFR rise |
| KTLO / Support / Incidents | 15% | 15% | 0% | Stable |

## 4. Top Systemic Bottlenecks & Recommended Actions
| ID | Bottleneck Signal | Root Cause Hypothesis | Recommended Action | Owner | Target Delta |
|---|---|---|---|---|---|
| BOT-01 | CFR rose to 12.1% | Tech-debt allocation dropped to 11%; flaky integration suite | Ring-fence 20% next-quarter capacity for test stability | Eng Dir | CFR <= 6% |
| BOT-02 | Lead time 3.6d | Median PR review wait is 26h | Adopt <400 LOC PR guideline + 4h review SLA | Staff Eng | Lead time <= 2d |

## 5. Reliability SLO & Error Budget Snapshot
| Service / Tier | SLO Target | Current 30d | Error Budget Remaining | Burn Alert |
|---|---|---|---|---|
| Checkout API (Tier 1) | 99.95% | 99.91% | 22% | Amber — freeze risky refactors |
| Auth Service (Tier 1) | 99.99% | 99.995% | 88% | Green — normal velocity |

## 6. Governance & Metric Guardrails
- **Scope Rule**: All metrics are aggregated at team/program level; never used for individual performance ranking.
- **Data Sources**: CI/CD deploy logs, Git PR telemetry, incident tracker, and quarterly sprint allocation tags.
- **Redaction Check**: Aggregated team metrics only; zero employee PII, credentials, or local machine paths.
- **Next Review**: Monthly Engineering Health Review on `YYYY-MM-DD` (re-check CFR, PR wait time, and 20% tech-debt ring-fence).
```

## Quality Checklist

- [ ] All 4 DORA metrics are reported at the team/program level with prior period, current value, and target.
- [ ] Delivery predictability (Say/Do) and reliability (SLO / COE closure) are tracked alongside speed.
- [ ] Capacity allocation compares actual vs. target split across Features, Tech Debt/Reliability, and KTLO.
- [ ] Every Red/Amber bottleneck links to an owned, measurable improvement action.
- [ ] No individual engineer rankings, HR/PII data, private credentials, or local machine paths appear.

## Anti-Patterns

- **Weaponizing metrics against individuals**: Tracking lines of code, commits per developer, or individual PR counts.
- **Speed without stability**: Celebrating higher deploy frequency while ignoring spiking Change Failure Rate or SLO burn.
- **Starving tech debt**: Running 80%+ feature allocation until incident toil and regression rates stall the roadmap.
- **Vanity dashboards without decisions**: Reporting numbers every month without triggering capacity or process changes.

## Next Skills

- `execution-drift-audit`: Deep-dive into specific milestones when Say/Do predictability drops below target.
- `incident-postmortem-coe`: Investigate systemic reliability gaps when CFR or MTTR breaches thresholds.
- `stakeholder-alignment-comms`: Present quarterly capacity rebalancing trade-offs to Product and Executive leadership.
- `decision-log-adr`: Record approved quarterly capacity guardrails (e.g., 20% tech-debt ring-fence).
