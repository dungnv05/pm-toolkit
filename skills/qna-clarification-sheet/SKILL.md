---
name: qna-clarification-sheet
description: Builds structured Q&A clarification sheets for cross-border delivery with option-based proposals, impact tags, recommended defaults, and client sign-off tracking for one-reply approval. Use when resolving spec ambiguities, business-rule questions, or edge cases with clients asynchronously. Do not use when stakeholder-discovery or decision-log-adr is a better fit.
license: MIT
metadata:
  pack: brse
  roles:
    - brse
  version: "1.0.0"
---

# Q&A Clarification Sheet

## Purpose

Eliminate slow back-and-forth email or chat threads with clients by structuring every open question into a traceable Q&A management sheet. Each entry presents concise context, concrete options, impact tags, and a recommended default so busy client counterparts can approve in a single reply.

## When to Use

- Consolidating open questions surfaced during spec review, sprint refinement, or UAT into one client-ready tracker.
- Asking cross-border clients to confirm business rules, UI edge cases, or data constraints asynchronously across time zones.
- Tracking pending answers, approval dates, and downstream spec updates so no clarification is lost in chat.
- Do **not** use when mapping initial project stakeholders and goals (`stakeholder-discovery` is a better fit) or recording formal architectural/program decisions after alignment (`decision-log-adr` is a better fit).

## Inputs

- **Required**: List of open questions or spec ambiguities, affected module/screen/API, and target answer deadline.
- **Optional**: Spec Gap Bridge output, proposed technical options, schedule/cost impact notes, and client reviewer role.

## Step-by-Step Workflow

1. **Assign stable IDs and scope tags**: Give every question a unique ID (e.g., `QNA-001`), module/screen reference, and source spec section.
2. **Tag priority and impact**: Classify each item by urgency (`Blocker`, `High`, `Medium`) and impact area (`Scope`, `Schedule`, `UX`, `Data`, `Security`).
3. **Rewrite open-ended questions into option-based proposals**: Replace vague "How should this work?" prompts with 2-3 clear options (Option A, Option B) and their trade-offs.
4. **State a recommended default**: Mark the engineering-preferred option and note when it will be adopted if no objection is raised (where contractually permitted).
5. **Track lifecycle status and sign-off**: Maintain clear states (`Open`, `Proposed`, `Answered`, `Reflected in Spec`, `Closed`) with responder role and date.
6. **Verify against the Quality Checklist**: Confirm every question is self-contained, one-reply approvable, and free of sensitive data or local paths.

## Output Template

```markdown
# Q&A Clarification Sheet: <Project / Module Name>

- **Owner**: <BrSE Role / Name> | **Client Reviewer**: <Client Role> | **Updated**: YYYY-MM-DD
- **Summary**: <Total: N | Open: X | Blockers: Y | Target Reply: YYYY-MM-DD HH:MM TZ>

## 1. Summary Tracker
| ID | Priority | Impact | Module / Ref | Question Summary | Recommended Option | Status | Due Date |
|---|---|---|---|---|---|---|---|
| QNA-001 | Blocker | Data / Schedule | <Sec 2.1> | <1-line summary> | Option A | Open | YYYY-MM-DD |
| QNA-002 | High | UX | <Screen 4> | <1-line summary> | Option B | Answered | YYYY-MM-DD |

## 2. Detailed Q&A Items

### QNA-001: <Short Descriptive Title>
- **Ref**: <Spec doc / screen / API> | **Priority**: Blocker | **Impact**: Data, Schedule
- **Context**: <2-3 lines explaining the ambiguity and why it matters>
- **Options**:
  - **Option A (Recommended)**: <Concrete behavior> — *Pros*: <Low effort, matches legacy>. *Cons*: <Constraint>.
  - **Option B**: <Alternative behavior> — *Pros*: <Flexible>. *Cons*: <+2d effort>.
- **One-Reply Prompt**: "Please reply `Approve Option A` or `Choose Option B` by YYYY-MM-DD HH:MM TZ."
- **Client Answer**: <Pending / Approved Option A by <Role> on YYYY-MM-DD>
- **Spec Sync**: <Not yet reflected / Updated in Spec v1.3>

## 3. Closed / Reflected Log
| ID | Final Ruling | Approved By | Approved Date | Reflected In |
|---|---|---|---|---|
| QNA-002 | <Option B selected> | <Client Role> | YYYY-MM-DD | <Spec v1.2 / Ticket #> |

### QNA-002: <Secondary High-Priority Question Title>
- **Ref**: <Screen 4 / API spec> | **Priority**: High | **Impact**: UX, Scope
- **Context**: <2 lines explaining the edge case and user-visible trade-off>
- **Options**:
  - **Option A**: <Strict validation> — *Pros*: <Cleaner data>. *Cons*: <Extra user step>.
  - **Option B (Recommended)**: <Permissive input with inline warning> — *Pros*: <Faster flow>. *Cons*: <Needs trim logic>.
- **One-Reply Prompt**: "Please reply `Approve Option B` or `Choose Option A` by YYYY-MM-DD HH:MM TZ."
- **Client Answer**: <Approved Option B by <Client Role> on YYYY-MM-DD>
- **Spec Sync**: <Updated in Spec v1.2 and linked acceptance criteria>

## 4. Escalation & Aging Policy
- **Blocker SLA**: <24 business hours; escalate via Hou-Ren-So Consult if overdue>
- **High / Medium SLA**: <48-72 business hours; adopt recommended default only if pre-agreed>
- **Closure Rule**: <Mark Closed only after the answer is reflected in specs and engineering tickets>
```

## Quality Checklist

- [ ] Every open question has a unique ID, source reference, priority, and impact tag.
- [ ] Questions use option-based proposals with a clear recommended default for one-reply approval.
- [ ] Blocker questions include an explicit reply deadline with timezone to prevent sprint slippage.
- [ ] Answered items track whether the ruling has been reflected back into specs or tickets.
- [ ] No private credentials, client PII, personal emails, or local machine paths appear in the output.

## Anti-Patterns

- **Open-ended interrogations**: Asking "Please clarify screen 5" without proposing concrete options or defaults.
- **Chat-only answers**: Leaving client rulings buried in Slack or email instead of logging them in the sheet.
- **Missing spec reflection**: Marking a question "Answered" while leaving the spec and acceptance criteria stale.
- **Bundling unrelated questions**: Combining three separate business rules into one Q&A row so partial approvals stall.

## Next Skills

- `decision-log-adr`: Promote high-impact client rulings from the Q&A sheet into permanent project decisions.
- `acceptance-criteria`: Translate confirmed Q&A answers into testable acceptance criteria.
- `hou-ren-so-reporting`: Send a concise consultation summary when Blocker Q&A items approach their deadline.
- `change-request-control`: Route answered items that expand baseline scope or effort into formal change control.
