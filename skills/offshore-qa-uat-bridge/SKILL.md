---
name: offshore-qa-uat-bridge
description: Aligns offshore QA and client UAT teams on handover readiness, bug triage translation, environment parity checks, reproducible defect reports, and client sign-off criteria. Use when preparing UAT handovers, translating cross-border defect reports, or resolving QA vs. UAT severity disputes. Do not use when acceptance-criteria or incident-postmortem-coe is a better fit.
license: MIT
metadata:
  pack: brse
  roles:
    - brse
  version: "1.0.0"
---

# Offshore QA & UAT Bridge

## Purpose

Eliminate friction between offshore QA teams and client UAT reviewers by standardizing handover packages, environment parity checks, reproducible defect translations, and objective release sign-off gates. Prevent "works on our staging" disputes and speed up UAT closure.

## When to Use

- Preparing an offshore build for client UAT handover with test evidence, known limitations, and test data notes.
- Translating terse or ambiguous client bug reports into reproducible engineering tickets with clear severity and root-cause context.
- Auditing environment parity (data, feature flags, locale, auth, browser/device) when UAT fails on a case QA passed.
- Facilitating daily UAT bug triage and formal client release sign-off.
- Do **not** use when writing story-level acceptance criteria before development (`acceptance-criteria` is a better fit) or running blameless production outage postmortems (`incident-postmortem-coe` is a better fit).

## Inputs

- **Required**: Release/build identifier, UAT scope (features/stories), QA test execution summary, and open defect list.
- **Optional**: Environment configuration matrix, client UAT test cases, severity SLA definitions, and known non-blocking limitations.

## Step-by-Step Workflow

1. **Verify UAT entry criteria and environment parity**: Compare offshore QA and client UAT environments across build SHA, seed data, feature flags, timezone/locale, and external integrations.
2. **Assemble the UAT handover packet**: Summarize executed test coverage, pass rate, known limitations, and step-by-step smoke verification instructions for client testers.
3. **Normalize and translate defect reports**: Convert client-reported issues into reproducible tickets with exact steps, expected vs. actual behavior, evidence links, and agreed severity.
4. **Separate true defects from spec gaps or change requests**: Tag each UAT finding as `Bug`, `Spec Gap`, `Environment/Data`, or `Enhancement (CR)` so triage stays objective.
5. **Track UAT exit criteria and sign-off**: Verify zero open Blocker/Critical defects, confirmed retests on fixed items, and explicit client sign-off for release.
6. **Verify against the Quality Checklist**: Confirm parity checks, reproducible steps, and sign-off gates are complete and free of credentials, PII, or local paths.

## Output Template

```markdown
# Offshore QA & UAT Bridge: <Release / Milestone Name>

- **BrSE Owner**: <Role / Name> | **Build / Tag**: <vX.Y.Z / SHA> | **Updated**: YYYY-MM-DD

## 1. UAT Handover Readiness
- **Scope Included**: <Features, stories, or bug fixes in this build>
- **QA Execution Summary**: <Passed: X / Total: Y | Automated: Z% | Open Known Issues: N>
- **Known Limitations / Out of Scope**: <Explicit items client should not log as bugs>

## 2. Environment Parity Matrix
| Dimension | Offshore QA Env | Client UAT Env | Parity Status | Notes |
|---|---|---|---|---|
| Build / Commit | <Tag / SHA> | <Tag / SHA> | Match / Drift | <Action if drift> |
| Seed / Test Data | <Dataset ref> | <Dataset ref> | Match / Drift | <Masking / sync note> |
| Locale / Timezone | <e.g., ja-JP / JST> | <e.g., ja-JP / JST> | Match / Drift | <Formatting check> |
| Feature Flags / APIs | <Flags / Sandbox> | <Flags / Sandbox> | Match / Drift | <Stub vs. live note> |

## 3. Translated Defect Triage Log
| Bug ID | Classification | Severity | Summary | Repro Steps (Condensed) | Expected vs. Actual | Owner | Status |
|---|---|---|---|---|---|---|---|
| UAT-01 | Bug | Critical | <Issue title> | <1->2->3> | <Exp vs. Act> | <Eng> | Fixing |
| UAT-02 | Spec Gap | Medium | <Ambiguous rule> | <1->2> | <Needs Q&A> | <BrSE> | In Q&A |
| UAT-03 | Env/Data | High | <Missing seed role> | <1->2> | <Sync UAT DB> | <Ops> | Resolved |
| UAT-04 | Enhancement (CR) | Low | <New export column> | <N/A> | <Out of baseline> | <PjM> | Routed to CR |

## 4. Severity & Retest SLA Alignment
| Severity | Definition | Target Fix SLA | Retest Owner |
|---|---|---|---|
| Blocker / Critical | Core flow broken, data loss, or security flaw | <24h> | Offshore QA -> Client UAT |
| High | Major feature impaired with no clean workaround | <48h> | Offshore QA -> Client UAT |
| Medium / Low | Minor UI or edge issue with workaround | <Next patch / Defer> | Offshore QA |

## 5. UAT Smoke Verification Checklist
- **Smoke Account / Role**: <Role-based test persona only — never paste credentials>
- **Core Scenarios Verified**: <Login/Auth, Primary CRUD flow, Locale/Timezone display, Error handling>

## 4. UAT Exit & Client Sign-Off Gate
- [ ] Zero open Blocker or Critical defects.
- [ ] All High defects fixed and retested in Client UAT with evidence attached.
- [ ] Deferred Medium/Low items documented with target release or CR ID.
- **Client Sign-Off**: <Pending / Approved by <Client Role> on YYYY-MM-DD>
```

## Quality Checklist

- [ ] Environment parity covers build version, test data, locale/timezone, and feature flags.
- [ ] Every defect has reproducible steps, expected vs. actual behavior, classification, and severity.
- [ ] Spec gaps and scope enhancements are separated from engineering bugs before fix assignment.
- [ ] UAT exit criteria and client sign-off status are explicit and auditable.
- [ ] No private credentials, real customer PII, test passwords, or local machine paths appear in the output.

## Anti-Patterns

- **Throwing builds over the wall**: Handing off UAT without QA evidence, test data notes, or known limitations.
- **Unverified "cannot reproduce" closures**: Closing client bugs without checking environment or data parity first.
- **Conflating bugs with new scope**: Letting client enhancement requests bypass change control as "UAT defects."
- **Vague sign-off**: Shipping without explicit confirmation that exit criteria were met.

## Next Skills

- `qna-clarification-sheet`: Route UAT findings classified as `Spec Gap` to structured client clarification.
- `change-request-control`: Route UAT findings classified as `Enhancement (CR)` through formal impact assessment.
- `hou-ren-so-reporting`: Escalate UAT blockers or sign-off schedule risks to client stakeholders early.
- `delivery-governance-retro`: Capture recurring QA/UAT escape patterns in the post-release retrospective.
