---
name: execution-drift-audit
description: Runs an AI-native execution audit comparing PRD, RFC, and milestone targets against actual commits, PRs, and issue states to surface silent scope creep, unowned blockers, and schedule drift. Use when verifying whether engineering execution matches committed plans, investigating hidden slippage, or preparing a mid-program course correction. Do not use when status-health-reporting or offshore-qa-uat-bridge is a better fit.
license: MIT
metadata:
  pack: tpm
  roles:
    - tpm
  version: "1.0.0"
---

# Execution Drift Audit

## Purpose

Detect execution drift from ground-truth engineering artifacts before it becomes a missed launch. Compare committed PRD, RFC, and milestone baselines against actual commits, pull requests, and issue tracker states to expose silent scope creep, unowned blockers, stale work-in-progress, and schedule slippage, then propose concrete recovery options.

## When to Use

- Running a mid-milestone or pre-code-freeze reality check against actual repository commits, PRs, and issue states.
- Investigating why reported status looks Green while burnup or integration progress feels stalled.
- Identifying silent scope creep (unplanned refactors, gold-plating, or unapproved feature additions) and unowned blockers.
- Do **not** use when formatting a routine weekly executive RAG report (`status-health-reporting` is a better fit) or triaging client UAT defect severity and reproduction steps (`offshore-qa-uat-bridge` is a better fit).

## Inputs

- **Required**: Baseline plan (PRD, RFC, or milestone target list with dates) and ground-truth execution evidence (recent commits/PR summaries, issue tracker statuses, or CI/test results).
- **Optional**: Cross-team dependency map, approved change requests, and prior audit findings.

## Step-by-Step Workflow

1. **Establish the baseline**: Extract the committed deliverables, non-goals, key RFC contracts, and milestone dates as the audit reference.
2. **Inspect ground-truth execution signals**: Cross-check commits, merged/open PRs, and ticket transitions against each baseline item (ignore verbal "almost done" claims without artifact evidence).
3. **Classify drift findings**: Tag each discrepancy into one of four categories: `Schedule Drift`, `Silent Scope Creep`, `Unowned Blocker`, or `Spec/Contract Divergence`.
4. **Quantify impact on critical path**: Assess whether each drift finding threatens the milestone date, NFRs, or downstream team handoffs.
5. **Draft targeted recovery options**: For every High/Critical drift item, propose 1-2 concrete recovery actions (descope, timebox, swarm, re-sequence, or formally escalate CR) with a single owner and deadline.
6. **Verify against the Quality Checklist**: Ensure every finding cites concrete evidence (PR/ticket ID, commit/date), remains objective and blameless, and redacts any secrets, PII, or local paths.

## Output Template

```markdown
# Execution Drift Audit: <Program / Milestone Name>

- **TPM Auditor**: <Role / Name> | **Audit Date**: YYYY-MM-DD | **Target Milestone**: YYYY-MM-DD
- **Baseline Sources**: <PRD v1.2, RFC-014, Milestone M2> | **Evidence Window**: YYYY-MM-DD to YYYY-MM-DD

## 1. Executive Drift Verdict
- **Overall Drift Level**: `Low` / `Moderate` / `High` / `Critical`
- **Summary**: <2-3 sentences on plan vs. reality, projected slip in days, and top driver>

## 2. Baseline vs. Actual Evidence Matrix
| Baseline Item | Planned Date | Reported Status | Ground-Truth Evidence (PRs / Commits / Tickets) | Drift Verdict |
|---|---|---|---|---|
| M2-1: Auth Token v2 | YYYY-MM-DD | Green | 0 PRs merged in 6d; PR #412 open with failing CI | **Schedule Drift (+4d)** |
| M2-2: Checkout API | YYYY-MM-DD | Green | 3 PRs merged; matches OpenAPI v1.2 contract | On Track |
| M2-3: Retry Worker | YYYY-MM-DD | Amber | PR #420 adds unplanned multi-region refactor | **Silent Scope Creep** |

## 3. Drift Findings & Root Signals
| ID | Category | Finding & Evidence | Critical-Path Impact | Severity |
|---|---|---|---|---|
| DRIFT-01 | Schedule Drift | PR #412 blocked on failing integration test for 4 days; no assignee update | Delays Core API integration by 4d | High |
| DRIFT-02 | Silent Scope Creep | PR #420 introduces multi-region active-active logic excluded in RFC Non-Goals | Adds ~5d unbudgeted QA/review load | High |
| DRIFT-03 | Unowned Blocker | Staging secret rotation ticket #889 unassigned for 5 days | Blocks load testing | Medium |

## 4. Recovery Plan & Decision Asks
| Drift ID | Recovery Action | Owner | Due Date | Verification Check |
|---|---|---|---|---|
| DRIFT-01 | Pair Platform + Core API lead to fix CI test or ship mock fallback | Lead A | YYYY-MM-DD | PR #412 green & merged |
| DRIFT-02 | Split multi-region refactor out of PR #420 into post-M2 backlog ticket | Lead B | YYYY-MM-DD | PR #420 scoped to M2 only |
| DRIFT-03 | Assign #889 to Infra on-call and complete rotation in staging | SRE Lead | YYYY-MM-DD | Staging smoke test passes |

## 5. Decision Asks & Next Audit Checkpoint
| Decision Needed | Options (Recommended First) | Decision Owner | Needed By |
|---|---|---|---|
| Defer multi-region refactor from M2 | Option A: Split to M3 (Recommended) / Option B: Slip M2 by +5d | Eng Dir + PM | YYYY-MM-DD |
| Approve mock fallback for Auth Token v2 | Option A: Use frozen JWT mock for 3d (Recommended) / Option B: Hold integration | Staff Eng | YYYY-MM-DD |

- **Next Drift Audit**: Scheduled for `YYYY-MM-DD` (verify PR #412 merge, PR #420 split, and #889 closure).
- **Escalation Threshold**: Any unresolved High drift item after 48h escalates to Engineering Director.
- **Dependency Sync**: Share updated ETA deltas with downstream owners in `cross-team-dependency-map`.
- **Change Control**: Route any approved scope additions through `change-request-control` with explicit swap.
- **Redaction Check**: Commit hashes, PR numbers, and ticket IDs only; zero secrets, tokens, or personal data.
```

## Quality Checklist

- [ ] Every baseline item is verified against concrete engineering evidence (PRs, commits, tickets, or CI), not verbal status alone.
- [ ] Drift findings are explicitly categorized (Schedule Drift, Silent Scope Creep, Unowned Blocker, or Spec/Contract Divergence).
- [ ] Critical-path impact is quantified in days or blocked downstream milestones.
- [ ] Every High/Critical finding has a single-owner recovery action with a due date and verification check.
- [ ] No private credentials, tokens, personal performance blame, customer PII, or local machine paths appear.

## Anti-Patterns

- **Trusting self-reported Green**: Repeating verbal standup optimism without checking actual PR/CI/ticket evidence.
- **Auditing without recovery options**: Listing problems without proposing concrete descoping, splitting, or escalation paths.
- **Blame-oriented tone**: Calling out individual engineers instead of focusing objectively on artifacts, scope, and blockers.
- **Confusing drift audit with weekly status**: Sending raw commit-level diagnostics to executives without distilling decisions.

## Next Skills

- `cross-team-dependency-map`: Update impacted interface freeze and integration dates based on verified drift.
- `change-request-control`: Route legitimate scope additions uncovered during the audit through formal change control.
- `status-health-reporting`: Reflect the verified RAG health and recovery plan in the next steering-committee digest.
- `stakeholder-alignment-comms`: Escalate High/Critical schedule slips or descoping trade-offs to sponsors.
