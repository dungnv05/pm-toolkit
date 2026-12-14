---
name: raid-risk-management
description: Builds and maintains an actionable RAID log (Risks, Assumptions, Issues, Dependencies) with probability-by-impact scoring, early-warning trigger thresholds, concrete mitigation and contingency plans, and named owners. Use when tracking delivery risks, auditing active blockers, or preparing risk reviews. Do not use when cross-team-dependency-map or incident-postmortem-coe is a better fit.
license: MIT
metadata:
  pack: pjm
  roles:
    - pjm
  version: "1.0.0"
---

# RAID Risk Management

## Purpose

Prevent delivery surprises by turning vague project worries into a scored, owned, and trigger-driven RAID log (Risks, Assumptions, Issues, Dependencies). Separate future risks from active issues, attach measurable early-warning triggers, and ensure every high-exposure item has both a preventive mitigation plan and a fallback contingency.

## When to Use

- Standing up a project RAID log at kickoff or refreshing it ahead of weekly governance and steering reviews.
- Scoring delivery, vendor, staffing, or compliance risks by Probability x Impact to prioritize mitigation effort.
- Tracking active project issues and external dependencies with clear escalation thresholds and named owners.
- Do **not** use when mapping complex multi-service technical architecture dependencies (`cross-team-dependency-map` is a better fit) or conducting blameless production outage root-cause analyses (`incident-postmortem-coe` is a better fit).

## Inputs

- **Required**: Current project phase/milestones, known risks/issues/assumptions/dependencies, and team roles.
- **Optional**: Prior RAID log, vendor SLA dates, budget contingency limits, and escalation path.

## Step-by-Step Workflow

1. **Classify each item cleanly into R, A, I, or D**: Distinguish *Risks* (uncertain future events), *Assumptions* (unverified beliefs), *Issues* (active blockers happening now), and *Dependencies* (external handoffs required).
2. **Score Risks using Probability x Impact (1-5 scale)**: Compute exposure (`P x I` = 1-25) and band into `Critical (15-25)`, `High (10-14)`, `Medium (5-9)`, and `Low (1-4)`.
3. **Define early-warning triggers**: Attach an observable threshold (date, metric, or missed gate) that automatically activates the contingency plan.
4. **Assign Mitigation (preventive) and Contingency (fallback) plans**: Pair every Critical/High risk with a proactive step to lower likelihood and a fallback if it hits.
5. **Enforce single-owner accountability and review dates**: Assign one named role and a next review date to every open row; close or archive resolved items cleanly.
6. **Verify against the Quality Checklist**: Confirm scores, triggers, and owners are complete and free of sensitive data or local paths.

## Output Template

```markdown
# RAID Log: <Project / Program Name>

- **PjM Owner**: <Role / Name> | **Review Cadence**: Weekly | **Updated**: YYYY-MM-DD
- **Exposure Summary**: <Critical Risks: X | Open Issues: Y | At-Risk Dependencies: Z>

## 1. Risks (Future Uncertain Events)
| ID | Risk Statement (If X, then Y) | P (1-5) | I (1-5) | Score | Trigger Threshold | Mitigation (Prevent) | Contingency (Fallback) | Owner | Status |
|---|---|---|---|---|---|---|---|---|---|
| R-01 | If vendor sandbox slips >3d, UAT start slips | 4 | 4 | 16 (Crit) | No access by YYYY-MM-DD | Escalate to vendor PM; prep mock | Run Phase 1 UAT on stubbed env | PjM | Open |

## 2. Assumptions (Unverified Beliefs)
| ID | Assumption | Validation Method | Impact if False | Owner | Validate By | Status |
|---|---|---|---|---|---|---|
| A-01 | Client legal approves copy in 3 business days | Confirm SLA with client lead | +1w launch slip | BA | YYYY-MM-DD | Unverified |

## 3. Issues (Active Blockers Happening Now)
| ID | Severity | Issue Description | Root Cause / Impact | Resolution Action | Owner | Target Fix | Status |
|---|---|---|---|---|---|---|---|
| I-01 | High | CI pipeline flaky on E2E suite | Blocks PR merges (~2h/day) | Quarantine flaky spec & fix runner | Eng Lead | YYYY-MM-DD | In Progress |

## 4. Dependencies (External Handoffs)
| ID | Needed From | Deliverable Needed | Needed By | Impact if Missed | Owner | Status |
|---|---|---|---|---|---|---|
| D-01 | Security Team | Pen-test sign-off report | YYYY-MM-DD | Blocks GA launch | PjM | On Track |
| D-02 | Client Ops | Production SSO metadata | YYYY-MM-DD | Blocks UAT auth | BrSE | At Risk |

## 5. Risk Scoring Rubric & Escalation Thresholds
| Band | Score (`P x I`) | Governance Action | Review Cadence |
|---|---|---|---|
| **Critical** | 15 - 25 | Immediate sponsor escalation + active contingency prep | Twice weekly |
| **High** | 10 - 14 | Named mitigation plan tracked in weekly status report | Weekly |
| **Medium** | 5 - 9 | Monitor trigger threshold; review at sprint boundary | Bi-weekly |
| **Low** | 1 - 4 | Accept and watch; no active spend | Monthly |

## 6. Recently Closed / Retired Items
| ID | Type | Summary | Closure Reason | Closed Date |
|---|---|---|---|---|
| R-00 | Risk | <Resolved risk example> | <Mitigation verified> | YYYY-MM-DD |
| I-00 | Issue | <Resolved blocker example> | <Fix deployed & verified> | YYYY-MM-DD |
| D-00 | Dependency | <Delivered external handoff> | <Sign-off received> | YYYY-MM-DD |

## 7. Escalation & Governance Cadence
- **Next RAID Review**: <YYYY-MM-DD> | **Escalation Path**: <PjM -> Sponsor>
```

## Quality Checklist

- [ ] Risks, Assumptions, Issues, and Dependencies are cleanly separated without mixing active blockers into future risks.
- [ ] Every Critical and High risk has a `P x I` score, observable trigger threshold, mitigation, and contingency plan.
- [ ] Every open row has a single named owner role and a concrete target date.
- [ ] Assumptions include an explicit validation method and deadline.
- [ ] No private credentials, personal emails, confidential vendor keys, or local machine paths appear in the output.

## Anti-Patterns

- **Write-once RAID graveyards**: Creating a RAID table at kickoff and never updating statuses or closing items.
- **Vague risk labels**: Writing "Schedule risk" instead of an `If <cause>, then <impact>` statement.
- **Ownerless rows**: Assigning "Team" or "TBD" so nobody executes the mitigation.
- **Missing triggers**: Listing a contingency plan without defining *when* to pull the trigger.

## Next Skills

- `status-health-reporting`: Surface top Critical/High RAID items and escalations in weekly executive health reports.
- `change-request-control`: Trigger a formal CR when a materialized risk or issue forces a scope, budget, or date re-baseline.
- `hou-ren-so-reporting`: Escalate client-owned dependencies or risks using conclusion-first Hou-Ren-So consultation.
- `delivery-governance-retro`: Review which risks materialized and update preventive checklists during phase closure.
