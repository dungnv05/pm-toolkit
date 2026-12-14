---
name: delivery-governance-retro
description: Runs structured milestone or SOW deliverable acceptance, SLA compliance tracking, phase-gate sign-off reviews, and post-project lessons-learned retrospectives. Use when closing a project phase, verifying SOW acceptance gates, or capturing actionable delivery improvements. Do not use when gtm-release-readiness or incident-postmortem-coe is a better fit.
license: MIT
metadata:
  pack: pjm
  roles:
    - pjm
  version: "1.0.0"
---

# Delivery Governance & Retro

## Purpose

Close project phases and SOW milestones with rigor, auditable sign-off, and lasting institutional learning. Verify every deliverable and SLA against baseline commitments, record formal phase-gate acceptance, and run a blameless retrospective that converts delivery lessons into owned process improvements.

## When to Use

- Conducting a stage-gate or phase-exit review (e.g., Design -> Build, UAT -> Go-Live, Project Closure).
- Verifying SOW deliverables, acceptance evidence, and SLA compliance before formal client or sponsor sign-off.
- Running a sprint, release, or post-project lessons-learned retrospective with concrete, owned action items.
- Do **not** use when coordinating product marketing, sales enablement, and launch tiers (`gtm-release-readiness` is a better fit) or analyzing production outages and MTTR (`incident-postmortem-coe` is a better fit).

## Inputs

- **Required**: Phase/milestone name, baseline deliverables and exit criteria, actual delivery metrics (schedule, budget, defect/SLA performance), and stakeholder feedback.
- **Optional**: Approved CR log, RAID closure summary, handover/support runbooks, and prior retro action items.

## Step-by-Step Workflow

1. **Audit deliverables against SOW/Charter exit criteria**: Check every committed artifact, link verification evidence, and flag any deferred items with explicit waiver or Phase 2 tracking.
2. **Review SLA and baseline performance**: Compare planned vs. actual schedule, budget/effort variance, defect escape rate, and contractual SLA compliance.
3. **Execute the Phase-Gate Sign-Off**: Record the formal gate ruling (`Pass`, `Conditional Pass with Waivers`, `Hold`) with approver role, date, and open conditions.
4. **Facilitate a blameless lessons-learned retrospective**: Synthesize what worked well (Keep), what caused friction (Fix), and what to try next (Experiment) using data rather than blame.
5. **Convert top 3-5 lessons into owned action items**: Assign a single owner, due date, and verification metric to each improvement so retro insights actually stick.
6. **Verify against the Quality Checklist**: Confirm sign-off evidence is complete, actions are owned, and no sensitive client/HR data or local paths appear.

## Output Template

```markdown
# Delivery Governance & Retro: <Project / Phase / Milestone Name>

- **PjM Owner**: <Role / Name> | **Gate**: <Phase Exit / SOW Closure> | **Date**: YYYY-MM-DD

## 1. Deliverable & SOW Acceptance Matrix
| ID | Committed Deliverable | Exit Criterion | Evidence / Artifact | Status | Waiver / Notes |
|---|---|---|---|---|---|
| D-01 | <Deliverable 1> | <Verified in UAT> | <Test report / Link> | Accepted | None |
| D-02 | <Deliverable 2> | <Ops runbook> | <Runbook v1.0> | Conditional | Minor doc update by YYYY-MM-DD |

## 2. Baseline & SLA Performance Summary
| Metric | Baseline / SLA Target | Actual | Variance | Notes |
|---|---|---|---|---|
| Schedule | YYYY-MM-DD | YYYY-MM-DD | +2d | Approved via CR-002 |
| Effort / Budget | 100 pts / 100% | 96 pts / 97% | -3% | Under budget |
| Defect / SLA | 0 P1 escapes; <4h P1 ack | 0 P1; 1.5h avg | Met | Compliant |

## 3. Phase-Gate Sign-Off Decision
- **Gate Ruling**: <Pass / Conditional Pass / Hold>
- **Approver**: <Sponsor / Client Role> | **Sign-Off Date**: YYYY-MM-DD
- **Handover Confirmed**: `[ ] Support/Ops Handover`, `[ ] RAID Closed/Transferred`, `[ ] Repo/Docs Archived`

## 4. Lessons-Learned Retrospective
- **Keep (What Worked Well)**: <Practice 1 with evidence>; <Practice 2>
- **Fix (What Caused Friction)**: <Bottleneck 1 with root cause>; <Bottleneck 2>
- **Experiment (Try Next Cycle)**: <Concrete process adjustment>

## 5. Actionable Improvement Backlog
| ID | Improvement Action | Owner | Due Date | Success Check |
|---|---|---|---|---|
| ACT-01 | <Add env parity check 3d before UAT> | QA Lead | YYYY-MM-DD | Zero env-drift bugs next UAT |
| ACT-02 | <Lock Q&A SLA in kickoff charter> | PjM / BrSE | YYYY-MM-DD | Avg Q&A turnaround <24h |
| ACT-03 | <Standardize CR scope-swap template> | PjM | YYYY-MM-DD | 100% mid-sprint adds logged |

## 6. Operational Handover & Archive Checklist
- **Support / Runbook Owner**: <Named Ops or Support role accepting post-launch ownership>
- **Residual Risks Transferred**: <List any open Low/Medium RAID items handed to Ops>
- **Artifacts Archived**: <Final Charter, CR Log, UAT Sign-Off, and Retro linked in project index>
- **Knowledge Transfer**: <Architecture, runbook, and credential-free setup notes handed off>
- **Post-Closure Check-In**: <30-day hypercare/SLA review scheduled for YYYY-MM-DD>
- **Client / Sponsor Feedback**: <CSAT or qualitative closure note recorded>
- **Playbook Update**: <Lessons fed back into team kickoff and QA checklists>
```

## Quality Checklist

- [ ] Every committed deliverable has an explicit acceptance status and linked verification evidence.
- [ ] Baseline vs. actual performance covers schedule, effort/budget, and SLA/quality metrics honestly.
- [ ] Phase-gate ruling, approver role, and operational handover checks are clearly recorded.
- [ ] Retrospective lessons are blameless and translated into 3-5 owned, measurable improvement actions.
- [ ] No private credentials, personal HR evaluations, client PII, or local machine paths appear in the output.

## Anti-Patterns

- **Rubber-stamp phase gates**: Approving closure without verifying deliverable evidence or operational handover.
- **Blame-focused retrospectives**: Pointing fingers at individuals instead of fixing system and process gaps.
- **Unowned retro wishlists**: Writing "communicate better" with no owner, deadline, or measurable check.
- **Skipping handover closure**: Leaving open RAID items or support ownership ambiguous after launch.

## Next Skills

- `decision-log-adr`: Archive final governance rulings and accepted waivers in the project decision log.
- `stakeholder-alignment-comms`: Share the executive closure summary and handover announcement with sponsors.
- `project-charter-wbs`: Apply captured lessons and improved estimates to the next project phase's charter.
- `raid-risk-management`: Close resolved risks or formally transfer residual operational risks to the support owner.
