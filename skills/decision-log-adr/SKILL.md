---
name: decision-log-adr
description: Captures durable DACI or RAPID product and program decisions alongside lightweight Architectural Decision Records (ADRs) with context, options, trade-off matrices, owners, and revisit triggers. Use when locking in a product, scope, governance, or lightweight technical decision, resolving a cross-team trade-off, or auditing why a past choice was made. Do not use when full system architecture design or rfc-technical-scoping is a better fit.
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

# Decision Log & Lightweight ADR

## Purpose

Create a durable, searchable record of consequential product, delivery, and lightweight technical decisions using DACI/RAPID governance and ADR structure. Capturing context, rejected alternatives, trade-offs, and revisit triggers prevents circular re-litigation and preserves institutional memory.

## When to Use

- Locking in a scope, priority, vendor, process, or lightweight technical choice after stakeholder discussion.
- Documenting who drove, approved, contributed to, and was informed of a decision (DACI or RAPID).
- Recording why an option was chosen over alternatives so future teams understand the trade-offs.
- Defining explicit revisit triggers (metrics, dates, or threshold breaches) that would reopen the decision.
- Do **not** use when designing full distributed system architecture or writing a deep engineering RFC with detailed NFRs and API schemas (`rfc-technical-scoping` is a better fit).

## Inputs

- **Required**: Decision statement or question, background context, at least 2 viable options (including "do nothing" if relevant), and decision owner/approver.
- **Optional**: Quantitative trade-off data (cost, latency, effort, risk), stakeholder input, target implementation date, and linked discovery or alignment docs.

## Step-by-Step Workflow

1. **Assign ID and governance roles**: Give the entry a sequential ID (e.g., `DEC-001` or `ADR-001`) and set status (`Proposed`, `Accepted`, `Superseded`, `Deprecated`). Assign DACI roles (Driver, Approver, Contributors, Informed) or RAPID equivalents with a single Approver.
2. **Capture the context and decision drivers**: Summarize the problem, constraints, and 3-5 weighted criteria (e.g., time-to-market, reliability, maintainability, cost) that govern the choice.
3. **Compare options objectively**: List at least 2 realistic alternatives and score them in a concise trade-off matrix against the decision drivers. Include concrete pros, cons, and irreversible risks.
4. **State the decision and consequences**: Write the chosen option in active, unambiguous language. Explicitly list positive outcomes, accepted downsides/tech debt, and required follow-up actions.
5. **Define revisit triggers**: Specify the exact conditions (e.g., traffic exceeds threshold, vendor SLA breaches, regulatory change, or review date) that justify revisiting this decision.
6. **Verify against the Quality Checklist**: Confirm that a newcomer reading this record six months later can understand *why* the choice was made without attending the original meeting.

## Output Template

```markdown
# <DEC-XXX / ADR-XXX>: <Short Imperative Decision Title>

- **Status**: Proposed | Accepted | Superseded by <ID> | Deprecated
- **Date**: YYYY-MM-DD
- **Governance (DACI)**:
  - **Driver**: <Role / Name>
  - **Approver**: <Single Role / Name>
  - **Contributors**: <Roles / Teams>
  - **Informed**: <Roles / Teams>

## Context & Decision Drivers
<2-4 sentences describing the problem, constraints, and why a decision is needed now.>

- **Driver 1**: <e.g., Delivery timeline / compliance deadline>
- **Driver 2**: <e.g., Operational simplicity / cost ceiling>
- **Driver 3**: <e.g., Reversibility / low migration risk>

## Options & Trade-Off Matrix
| Option | Summary | Driver 1 | Driver 2 | Driver 3 | Key Risk / Downside |
|---|---|---|---|---|---|
| Option 1 (Chosen) | <Brief description> | High | Med | High | <Main trade-off> |
| Option 2 | <Brief description> | Low | High | Med | <Main trade-off> |
| Option 3 (Status Quo) | <Do nothing> | Low | Low | High | <Cost of inaction> |

## Decision
We will adopt **Option 1 (<Name>)** because <1-2 sentences tying directly to the top decision drivers>.

## Consequences & Follow-Up Actions
- **Positive**: <Expected benefit>
- **Accepted Trade-Offs**: <Known limitation or debt we consciously accept>
- **Actions**:
  - [ ] <Action item> — Owner: <Role>, Due: YYYY-MM-DD

## Revisit Triggers
Reopen this decision only if one of the following occurs:
- <Trigger 1: e.g., Metric or scale threshold breached>
- <Trigger 2: e.g., Scheduled review date YYYY-MM-DD or dependency change>
```

## Quality Checklist

- [ ] Exactly one Approver is named in DACI/RAPID governance.
- [ ] At least 2 concrete options are compared against explicit decision drivers.
- [ ] Both positive outcomes and accepted trade-offs/downsides are documented honestly.
- [ ] At least one measurable or time-bound revisit trigger is defined.
- [ ] Status and date are set, and superseded decisions link to their replacement ID.
- [ ] No private credentials, personal emails, or local machine paths appear in the output.

## Anti-Patterns

- **Post-hoc rationalization without alternatives**: Listing only the chosen option with no rejected alternatives or trade-offs.
- **Committee approval**: Naming a group as Approver instead of a single accountable decision-maker.
- **Missing revisit triggers**: Leaving decisions either permanently frozen or endlessly re-debated on whim.
- **Over-engineering an ADR into a full RFC**: Putting 10 pages of schema specs and sequence diagrams here instead of using `rfc-technical-scoping`.

## Next Skills

- `stakeholder-alignment-comms`: Broadcast the accepted decision and rationale to Informed stakeholders.
- `acceptance-criteria`: Translate the decision's behavioral or operational requirements into testable criteria.
- `rfc-technical-scoping`: Expand a lightweight technical direction into a full engineering RFC (TPM track).
- `raid-risk-management`: Log any accepted trade-offs or residual risks into the project RAID log (PjM track).
