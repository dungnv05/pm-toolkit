---
name: stakeholder-alignment-comms
description: Builds Power x Interest maps, RACI alignment tables, BLUF/Pyramid executive memos, escalations, and difficult stakeholder messages. Use when aligning cross-functional stakeholders, drafting an executive brief, writing a sensitive escalation or pushback message, or clarifying ownership across teams. Do not use when status-health-reporting or hou-ren-so-reporting is a better fit.
license: MIT
metadata:
  pack: core
  roles:
    - pm
    - brse
    - pjm
    - tpm
  version: "1.0.0"
---

# Stakeholder Alignment & Communications

## Purpose

Turn complex project context into clear, audience-tailored alignment artifacts: Power x Interest engagement plans, RACI ownership matrices, Bottom Line Up Front (BLUF) / Pyramid Principle memos, and calm, fact-based escalations or difficult messages that drive a specific decision or action.

## When to Use

- Mapping stakeholder influence and interest to plan engagement cadence and messaging depth.
- Clarifying who is Responsible, Accountable, Consulted, and Informed (RACI) across competing teams.
- Drafting an executive brief, trade-off memo, or alignment proposal using BLUF / Pyramid structure.
- Writing a difficult message (pushback on scope, timeline slip, resource conflict, or executive escalation) without blame or ambiguity.
- Do **not** use when producing recurring RAG/burnup steering digests (`status-health-reporting` is a better fit) or structured Japan/offshore Hou-Ren-So updates and bilingual minutes (`hou-ren-so-reporting` is a better fit).

## Inputs

- **Required**: Target audience (roles and level), core message or ask, key facts/evidence, and desired decision or action with deadline.
- **Optional**: Stakeholder list from discovery, prior agreements, options considered, constraints, and sensitivities or political context.

## Step-by-Step Workflow

1. **Select the right artifact(s)**: Choose from Power x Interest Matrix, RACI Table, BLUF Executive Memo, or Escalation / Difficult Message based on the user's goal. Combine only when needed.
2. **Analyze audience and stakes**: Identify what each stakeholder cares about (revenue, risk, schedule, engineering load), how much decision power they hold, and what objection they are likely to raise first.
3. **Lead with the Bottom Line Up Front (BLUF)**: Put the core takeaway, recommendation, or explicit ask in the first 2-3 sentences before supporting evidence.
4. **Structure supporting logic (Pyramid Principle)**: Group supporting points into 2-4 mutually exclusive themes backed by concrete facts, dates, or trade-offs. Separate facts from interpretation.
5. **Make ownership and asks unmistakable**: For RACI, enforce exactly one **A** (Accountable) per deliverable. For escalations, state the impact, 2-3 concrete options with a clear recommendation, and the exact decision needed by a specific date.
6. **Tone-check for difficult messages**: Remove blame, hedging, and emotional language. Acknowledge constraints, state the impact plainly, and anchor on forward-looking options.
7. **Verify against the Quality Checklist**: Ensure the message can be skimmed in under 60 seconds and leaves zero ambiguity about next steps.

## Output Template

```markdown
# Stakeholder Alignment Packet: <Topic>

- **Author**: <Role / Name>
- **Audience**: <Target Roles / Sponsors>
- **Date**: YYYY-MM-DD
- **Ask / Decision Needed By**: <Specific decision or confirmation> by YYYY-MM-DD

## 1. BLUF Executive Memo
**Bottom Line**: <1-2 sentences stating the core situation, recommendation, and ask.>

**Why Now / Key Evidence**:
- **Impact**: <Quantified or concrete business/delivery impact>
- **Root Cause / Context**: <Neutral, fact-based summary>
- **Recommendation**: <Preferred path and why it beats alternatives>

**Options Considered** (for escalations or trade-offs):
| Option | Scope / Schedule Impact | Risk / Trade-Off | Recommended? |
|---|---|---|---|
| Option A: <Name> | <Impact> | <Trade-off> | Yes |
| Option B: <Name> | <Impact> | <Trade-off> | No |

## 2. Power x Interest Engagement Plan (Include When Mapping Stakeholders)
| Stakeholder | Power | Interest | Quadrant Strategy | Cadence & Channel |
|---|---|---|---|---|
| <Role / Group> | High / Low | High / Low | Manage Closely / Keep Satisfied / Keep Informed / Monitor | <Weekly 1:1 / Async memo> |

## 3. RACI Alignment Matrix (Include When Clarifying Ownership)
| Deliverable / Decision | Responsible (R) | Accountable (A) | Consulted (C) | Informed (I) |
|---|---|---|---|---|
| <Workstream 1> | <Role> | <Single Role> | <Roles> | <Roles> |

## 4. Direct Message / Escalation Draft (Optional)
**Subject**: [Action Needed by YYYY-MM-DD] <Concise Topic>

Hi <Audience>,

<BLUF: 1-2 sentences with the core update and exact ask.>

- **What changed**: <Fact-based summary>
- **Impact**: <Concrete effect on date, scope, or quality>
- **Proposed path**: <Recommended option + brief rationale>

Please confirm <Option A> or share feedback by **YYYY-MM-DD** so we can keep <milestone> on track.
```

## Quality Checklist

- [ ] The main takeaway and explicit ask appear in the opening 2-3 sentences (BLUF).
- [ ] Every RACI row has exactly one Accountable (`A`) owner and at least one Responsible (`R`) owner.
- [ ] Escalations present concrete options with a clear recommendation rather than dumping an open problem.
- [ ] Tone is calm, neutral, and blameless; facts are separated from assumptions.
- [ ] Decision owner and response deadline are explicitly stated.
- [ ] No private credentials, personal emails, or local machine paths appear in the output.

## Anti-Patterns

- **Burying the lead**: Writing three paragraphs of chronological backstory before stating what you need.
- **Multiple Accountable owners in RACI**: Assigning two `A`s to one row, which guarantees diffused ownership.
- **Blame-heavy escalations**: Pointing fingers at teams instead of stating facts, impacts, and recovery options.
- **One-size-fits-all messaging**: Sending raw engineering logs to executives or vague high-level slogans to delivery leads.

## Next Skills

- `decision-log-adr`: Record the final decision once stakeholders approve an option.
- `status-health-reporting`: Transition into recurring RAG/burnup steering digests (PjM track).
- `hou-ren-so-reporting`: Format structured Report-Contact-Consult updates or bilingual minutes (BrSE track).
- `change-request-control`: Formalize scope, schedule, or budget changes if alignment requires a baseline update (PjM track).
