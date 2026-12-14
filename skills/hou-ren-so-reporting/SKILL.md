---
name: hou-ren-so-reporting
description: Structures disciplined Hou-Ren-So (Report-Contact-Consult) client communications with conclusion-first framing, early bad-news or delay escalation, async timezone handoffs, and bilingual-ready meeting minutes. Use when sending client progress reports, escalating risks, handing off work across time zones, or publishing action-oriented minutes. Do not use when status-health-reporting or stakeholder-alignment-comms is a better fit.
license: MIT
metadata:
  pack: brse
  roles:
    - brse
  version: "1.0.0"
---

# Hou-Ren-So Reporting

## Purpose

Deliver crisp, trustworthy cross-border client communications grounded in the Hou-Ren-So (Report, Contact, Consult) discipline. Lead with the conclusion, escalate bad news early with recovery options, eliminate timezone deadlocks during async handoffs, and capture meeting decisions with zero ambiguity.

## When to Use

- Sending daily or weekly client progress reports (Houkoku) that need conclusion-first clarity.
- Sharing timely operational updates or schedule/scope alerts (Renraku) across offshore and client time zones.
- Escalating blockers, delays, or trade-offs for client consultation (Soudan) with concrete options and a recommendation.
- Publishing structured meeting minutes (Gijiroku) with owners, due dates, and bilingual-ready terminology.
- Do **not** use when building executive RAG/burnup steering digests (`status-health-reporting` is a better fit) or designing stakeholder Power x Interest maps and RACI plans (`stakeholder-alignment-comms` is a better fit).

## Inputs

- **Required**: Communication mode (Report, Contact, Consult, Async Handoff, or Meeting Minutes), audience, core conclusion or issue, and current status facts.
- **Optional**: Impacted milestones, proposed recovery options, timezone window, attendee list, and open action items.

## Step-by-Step Workflow

1. **Select the Hou-Ren-So mode and lead with the conclusion**: State the bottom-line status, alert, or decision request in the first 2 lines (conclusion-first).
2. **Present facts before interpretation**: Separate verified progress, metrics, or root causes from assumptions so the client can trust the signal.
3. **Frame bad news with impact and options**: When escalating a delay or defect, quantify schedule/scope impact and provide 2-3 actionable options with a recommended path.
4. **Structure async timezone handoffs**: State what finished today, what is blocked, what the next timezone must do first, and the exact response deadline with timezone label (e.g., JST/UTC).
5. **Lock meeting minutes to decisions and actions**: Capture agreed decisions, open questions, and named action items with due dates rather than raw transcripts.
6. **Verify against the Quality Checklist**: Confirm tone is calm, factual, conclusion-first, and free of sensitive credentials, PII, or local paths.

## Output Template

```markdown
# Hou-Ren-So Update: <Topic / Sprint / Meeting Title>

- **Mode**: Report (Houkoku) / Contact (Renraku) / Consult (Soudan) / Minutes | **Date**: YYYY-MM-DD (<TZ>)
- **From**: <BrSE / Delivery Team> | **To**: <Client Lead / Counterpart>

## 1. Conclusion First (TL;DR)
- **Status / Headline**: <On Track / At Risk / Delayed — 1-sentence conclusion>
- **Action Needed from Client**: <None (FYI) / Approve Option A by YYYY-MM-DD HH:MM TZ>

## 2. Verified Facts & Progress
- **Completed**: <Deliverables or tasks finished since last update>
- **In Progress**: <Active work and expected completion>
- **Key Metrics**: <e.g., 14/16 stories done, 2 UAT defects open>

## 3. Escalation / Consultation (Use for Delays or Bad News)
- **Issue & Root Cause**: <Factual description without blame>
- **Impact**: <Exact effect on schedule, scope, or quality>
- **Options & Recommendation**:
  - **Option A (Recommended)**: <Action, trade-off, recovery date>
  - **Option B**: <Alternative action and trade-off>

## 4. Async Timezone Handoff
- **Ready for Next Shift / Client Review**: <Links, PRs, or test builds>
- **Blocked Waiting On**: <Specific dependency and owner>
- **Decision Deadline**: <YYYY-MM-DD HH:MM TZ to avoid slippage>

## 5. Meeting Decisions & Action Items (Minutes Mode)
| ID | Type (Decision / Action) | Summary | Owner | Due Date | Status |
|---|---|---|---|---|---|
| M-01 | Decision | <Agreed rule or scope call> | <Role> | YYYY-MM-DD | Agreed |
| A-01 | Action | <Concrete next step> | <Role> | YYYY-MM-DD | Open |
| A-02 | Action | <Confirm dependency or test data> | <Client Role> | YYYY-MM-DD | Open |
| Q-01 | Open Question | <Unresolved item routed to Q&A sheet> | <BrSE> | YYYY-MM-DD | Routed |

## 6. Escalation & Cadence Guardrails
- **Next Scheduled Report**: <YYYY-MM-DD HH:MM TZ>
- **Early-Warning Trigger**: <Condition that triggers an immediate out-of-band Contact/Consult alert>
- **Bilingual Term Reference**: <Key English-explained terms aligned across client and offshore teams>
- **Distribution List**: <Client Lead, Offshore Tech Lead, PjM>
- **Confirmation Channel**: <Shared project channel or email thread reference>
- **Escalation Path**: <Who to notify if client reply misses deadline>
```

## Quality Checklist

- [ ] The main conclusion and any required client action appear in the first section.
- [ ] Bad news or delays include quantified impact and at least two concrete recovery options.
- [ ] Timezone labels (e.g., JST, ICT, UTC) are explicit on every handoff and deadline.
- [ ] Meeting minutes record decisions and owned action items rather than unedited chat logs.
- [ ] No private credentials, personal emails, client PII, or local machine paths appear in the output.

## Anti-Patterns

- **Burying bad news**: Hiding a 3-day slip at the bottom of a long chronological progress update.
- **Escalating without options**: Reporting a blocker with "please advise" instead of proposing a recommended path.
- **Ambiguous deadlines**: Writing "by EOD tomorrow" without specifying the timezone.
- **Transcript-style minutes**: Dumping raw discussion notes without extracting decisions and owners.

## Next Skills

- `qna-clarification-sheet`: Track open technical or business questions raised during client meetings.
- `decision-log-adr`: Promote major scope or architecture rulings from meeting minutes into a durable decision log.
- `offshore-qa-uat-bridge`: Align on defect severity and release readiness when escalating QA/UAT blockers.
- `stakeholder-alignment-comms`: Escalate multi-team or executive alignment issues beyond routine BrSE cadence.
