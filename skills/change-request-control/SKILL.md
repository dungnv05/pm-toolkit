---
name: change-request-control
description: Governs post-baseline scope, schedule, or budget changes through structured CR intake, triple-constraint impact analysis, re-baseline options, and a formal approval packet. Use when evaluating new client requests, mid-project scope additions, or baseline adjustments. Do not use when decision-log-adr or prioritization-roadmap is a better fit.
license: MIT
metadata:
  pack: pjm
  roles:
    - pjm
  version: "1.0.0"
---

# Change Request Control

## Purpose

Protect project predictability from silent scope creep by routing every post-baseline change through a transparent, math-backed Change Request (CR) process. Quantify the exact triple-constraint impact (Scope, Schedule, Cost/Effort), present trade-off options, and secure formal sponsor or client sign-off before execution.

## When to Use

- Receiving a new feature request, regulatory tweak, or scope expansion after the Project Charter or SOW baseline is locked.
- Assessing the schedule, budget, and risk impact of a client-requested change during development or UAT.
- Preparing a formal CR approval packet with re-baseline options (absorb via trade-off, extend timeline, or add budget).
- Do **not** use when logging a technical architecture choice within existing scope (`decision-log-adr` is a better fit) or ranking unscheduled roadmap ideas for future quarters (`prioritization-roadmap` is a better fit).

## Inputs

- **Required**: Change description and requester, current approved baseline (scope, target date, budget/effort), and business justification.
- **Optional**: Engineering/QA effort estimate, affected WBS/milestones, contract rate card, and approval authority (CCB / Sponsor).

## Step-by-Step Workflow

1. **Log CR intake and classify change type**: Assign a unique CR ID (`CR-001`), requester, submission date, and type (`Scope Addition`, `Scope Reduction`, `Schedule Shift`, `Regulatory/Urgent`).
2. **Analyze triple-constraint impact**: Quantify exact deltas across **Scope** (deliverables/ACs added or removed), **Schedule** (critical-path days shifted), **Cost/Effort** (person-days and budget delta), and **Quality/Risk**.
3. **Identify downstream ripple effects**: Check impacts on QA/UAT cycles, external dependencies, documentation, and already-completed work (rework cost).
4. **Build 2-3 re-baseline options**: Always present clear trade-offs — e.g., *Option A: Add scope + extend date/budget*, *Option B: Swap equal-effort P1 scope to hold date/budget*, *Option C: Defer to Phase 2*.
5. **Issue formal approval packet and update baselines**: Record the approver's ruling (`Approved`, `Approved with Swap`, `Deferred`, `Rejected`) and list the exact artifacts to re-baseline.
6. **Verify against the Quality Checklist**: Confirm numbers reconcile, zero unapproved work starts, and no sensitive financial/PII data or local paths appear.

## Output Template

```markdown
# Change Request Packet: CR-<NNN> — <Short Title>

- **PjM Owner**: <Role / Name> | **Requester**: <Role> | **Submitted**: YYYY-MM-DD | **Status**: Proposed / Approved / Deferred / Rejected

## 1. Change Summary & Justification
- **Requested Change**: <Concrete description of what is being added, modified, or removed>
- **Business Driver**: <Why this change is needed now and cost of waiting>
- **Baseline Reference**: <Charter / SOW v1.0, WBS IDs affected>

## 2. Triple-Constraint Impact Analysis
| Dimension | Current Baseline | Proposed Delta | Revised Baseline | Notes |
|---|---|---|---|---|
| **Scope** | <Baseline deliverables> | <+X stories / -Y items> | <Updated scope> | <Rework included?> |
| **Schedule** | <Go-Live YYYY-MM-DD> | <+N working days> | <Revised YYYY-MM-DD> | <Critical path impact> |
| **Effort / Cost** | <X person-days / $Y> | <+A days / +$B> | <Revised total> | <Includes QA + UAT> |
| **Risk / Quality** | <Current risk level> | <New risk introduced> | <Mitigation required> | <Regression scope> |

## 3. Re-Baseline Options & Recommendation
- **Option A — Extend Date & Budget**: Deliver CR in current release; shifts Go-Live by `+5d` and adds `+6 person-days`.
- **Option B — Scope Swap (Recommended)**: Hold Go-Live date and budget by deferring `<P1 Item X (6d)>` to Phase 2.
- **Option C — Defer to Phase 2**: Keep current baseline untouched; queue CR for next release.

## 4. Formal Approval & Baseline Sync
- **Decision Authority**: <Sponsor / Client CCB> | **Decision Deadline**: YYYY-MM-DD
- **Decision**: <Pending / Approved Option B by <Role> on YYYY-MM-DD>
- **Artifacts to Update Upon Approval**: `[ ] WBS / Schedule`, `[ ] Sprint Backlog`, `[ ] RAID Log`, `[ ] SOW Addendum`

## 5. Rework, Regression & Dependency Checklist
- **Completed Work Impacted**: <List any merged PRs, designs, or specs that require rework>
- **QA / UAT Regression Effort**: <Additional test cases and regression days included in total>
- **External Dependencies**: <Vendor, legal, or partner sign-offs affected by this change>

## 6. Change Request Log Summary
| CR ID | Title | Type | Effort Delta | Schedule Delta | Decision | Date |
|---|---|---|---|---|---|---|
| CR-001 | <Short title> | Scope Addition | +6d | 0d (Swapped) | Approved | YYYY-MM-DD |
| CR-002 | <Short title> | Regulatory | +3d | +2d | Proposed | YYYY-MM-DD |
| CR-003 | <Short title> | Scope Reduction | -2d | 0d | Approved | YYYY-MM-DD |

## 7. Change Control Guardrails
- **No Unapproved Execution**: <Engineering starts CR work only after written CCB/Sponsor sign-off>
- **Baseline Versioning**: <Increment Charter/WBS version on every approved CR>
```

## Quality Checklist

- [ ] Impact analysis explicitly quantifies Scope, Schedule (critical path), Effort/Cost (including QA/rework), and Risk.
- [ ] At least two actionable options (including a scope-swap or defer option) are presented with a clear recommendation.
- [ ] Approval authority, decision deadline, and post-approval baseline artifacts are named.
- [ ] No engineering work is assumed to start before formal approval is recorded.
- [ ] No private credentials, confidential personal rates, PII, or local machine paths appear in the output.

## Anti-Patterns

- **Silent scope absorption**: Accepting "small favors" informally until the milestone slips without explanation.
- **Forgetting QA and rework**: Estimating only dev coding hours and omitting regression testing, UAT, and spec updates.
- **Binary yes/no framing**: Presenting only "delay the launch" instead of offering a scope-swap option.
- **Unreflected approvals**: Approving a CR in email without updating the WBS, RAID log, and status baseline.

## Next Skills

- `decision-log-adr`: Record the approved CR ruling in the project's canonical decision log.
- `project-charter-wbs`: Update the WBS, milestone dates, and scope baseline once the CR is approved.
- `status-health-reporting`: Reflect the approved re-baseline cleanly in the next weekly RAG status report.
- `raid-risk-management`: Add any new schedule or regression risks introduced by the approved change.
