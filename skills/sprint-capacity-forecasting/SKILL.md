---
name: sprint-capacity-forecasting
description: Forecasts realistic sprint and release capacity by accounting for PTO, public holidays, support or bug-fix overhead, historical velocity and throughput ranges, and commitment buffers. Use when planning upcoming sprints, checking milestone feasibility, or sizing team commitments. Do not use when prioritization-roadmap or eng-program-metrics is a better fit.
license: MIT
metadata:
  pack: pjm
  roles:
    - pjm
  version: "1.0.0"
---

# Sprint Capacity & Forecasting

## Purpose

Replace wishful sprint commitments with math-backed capacity and delivery forecasts. Factor in PTO, public holidays, ceremonies, on-call/support tax, and historical velocity or throughput ranges so teams commit sustainably and flag milestone feasibility gaps early.

## When to Use

- Calculating net available engineering and QA capacity before sprint planning or PI planning.
- Forecasting how many sprints are required to finish a milestone backlog using P50 (likely) and P85 (conservative) throughput ranges.
- Checking whether a fixed target date is feasible under current staffing, PTO, and unplanned support load.
- Do **not** use when deciding *which* features deliver the highest business value (`prioritization-roadmap` is a better fit) or tracking org-wide DORA/engineering health metrics (`eng-program-metrics` is a better fit).

## Inputs

- **Required**: Sprint length, team roster with roles, planned PTO/holidays, and historical velocity (story points) or throughput (items/sprint) over the last 3-6 sprints.
- **Optional**: Unplanned support/bug-fix percentage, ceremony overhead, onboarding ramp factors, and remaining milestone backlog size.

## Step-by-Step Workflow

1. **Compute gross vs. net person-days**: Start from sprint working days per member, subtract PTO, public holidays, and onboarding/part-time splits.
2. **Deduct non-feature overhead**: Apply explicit deductions for sprint ceremonies, code reviews, on-call/support rotation, and carry-over bug fixes (typically 15-25%).
3. **Derive historical velocity and throughput bands**: Calculate rolling average, P50 (median), and P85 (conservative) delivery rates from recent completed sprints.
4. **Apply commitment buffer and capacity ratio**: Scale historical velocity by the upcoming sprint's net capacity ratio and reserve a 10-15% buffer for unplanned work.
5. **Run milestone feasibility check**: Compare remaining backlog against P50 and P85 forecast curves to classify the target date as `Feasible`, `At Risk`, or `Infeasible without trade-off`.
6. **Verify against the Quality Checklist**: Confirm math reconciles cleanly, assumptions are stated, and no sensitive HR/PII data or local paths appear.

## Output Template

```markdown
# Sprint Capacity & Forecast: <Sprint N / Release Name>

- **PjM Owner**: <Role / Name> | **Sprint Window**: YYYY-MM-DD to YYYY-MM-DD | **Updated**: YYYY-MM-DD

## 1. Net Team Capacity Table
| Role / Member | Gross Days | PTO / Holidays | Overhead (Ceremony / Support) | Net Focus Days | Focus Factor |
|---|---|---|---|---|---|
| Backend Eng (2) | 20.0 | -2.0 | -3.6 (20%) | 14.4 | 72% |
| Frontend Eng (2) | 20.0 | -1.0 | -3.8 (20%) | 15.2 | 76% |
| QA Eng (1) | 10.0 | 0.0 | -2.0 (20%) | 8.0 | 80% |
| **Total** | **50.0** | **-3.0** | **-9.4** | **37.6** | **75%** |

## 2. Historical Velocity & Throughput Baseline (Last 4 Sprints)
| Metric | S-4 | S-3 | S-2 | S-1 | Rolling Avg | Conservative (P85) |
|---|---|---|---|---|---|---|
| Completed Points | 34 | 38 | 31 | 37 | 35.0 | 31.0 |
| Completed Items | 11 | 13 | 10 | 12 | 11.5 | 10.0 |

## 3. Recommended Sprint Commitment
- **Capacity Ratio vs. Baseline**: <e.g., 37.6 / 40.0 = 94%>
- **Target Commitment**: <e.g., 28-31 pts (includes 12% unplanned buffer)>
- **Stretch / Optional Queue**: <e.g., +4 pts if zero P1 escalations occur>

## 4. Milestone Feasibility Forecast
- **Remaining Scope**: <e.g., 95 pts across 3 remaining sprints>
- **P50 Forecast (Likely)**: <3.0 sprints — lands on YYYY-MM-DD (On Track)>
- **P85 Forecast (Conservative)**: <3.4 sprints — slips +4d (At Risk)>
- **Recommended Lever**: <De-scope 10 pts of P1 items OR shift date by 1 sprint>

## 5. Carry-Over, Support Tax & Risk Buffers
| Factor | Allocation | Rationale | Trigger to Re-Forecast |
|---|---|---|---|
| Carry-Over Debt | <e.g., 4 pts> | Unfinished QA/review from prior sprint | >15% carry-over for 2 consecutive sprints |
| Unplanned Support / Bugs | <e.g., 15% capacity> | Historical P1/P2 interrupt rate | Support load exceeds 25% in-sprint |
| Commitment Buffer | <e.g., 12% points> | Protects sprint goal from estimation variance | Buffer consumed before mid-sprint |

## 6. Capacity Sign-Off & Assumptions
- **Working Days Formula**: <Sprint days - PTO - Holidays - Ceremony/Support overhead>
- **Onboarding / Ramp**: <New members modeled at 50% focus factor for first 2 sprints>
- **Alignment Confirmed**: <Tech Lead and QA Lead reviewed net capacity before sprint commitment>
- **Next Review**: <Mid-sprint burnup check on Day 5 to validate commitment buffer>
```

## Quality Checklist

- [ ] PTO, public holidays, and support/ceremony overhead are explicitly deducted from gross days.
- [ ] Forecast uses real historical velocity or throughput ranges (both likely P50 and conservative P85).
- [ ] A clear commitment buffer is reserved rather than planning at 100% theoretical capacity.
- [ ] Milestone feasibility states a concrete verdict and trade-off lever if the target date is at risk.
- [ ] No private HR details, personal emails, or local machine paths appear in the output.

## Anti-Patterns

- **Planning at 100% gross hours**: Ignoring holidays, code reviews, meetings, and production support tax.
- **Single-point optimistic forecasts**: Promising a fixed launch date using the team's best-ever sprint velocity.
- **Treating story points as cross-team currency**: Comparing raw velocity numbers across different teams.
- **Hiding carry-over debt**: Failing to deduct unfinished work from the previous sprint before committing new scope.

## Next Skills

- `status-health-reporting`: Feed P50/P85 burnup projections into weekly steering-committee health reports.
- `raid-risk-management`: Log staffing gaps or infeasible milestone dates as active schedule risks.
- `change-request-control`: Use capacity math to quantify schedule impact when new scope is requested mid-release.
- `project-charter-wbs`: Re-baseline WBS milestone dates when sustained capacity shifts occur.
