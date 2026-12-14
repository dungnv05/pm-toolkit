---
name: spec-gap-bridge
description: Bridges cross-border specification gaps by surfacing implicit assumptions, unstated edge cases, locale or business-rule mismatches, and terminology ambiguities between client requirements and offshore engineering teams. Use when translating client spec sheets, legacy docs, or high-context briefs into unambiguous engineering inputs. Do not use when prd-authoring or rfc-technical-scoping is a better fit.
license: MIT
metadata:
  pack: brse
  roles:
    - brse
  version: "1.0.0"
---

# Spec Gap Bridge

## Purpose

Turn high-context or cross-border client specifications into an explicit, engineering-ready gap analysis. By reading between the lines of client spec sheets, spreadsheets, and verbal briefs, this skill surfaces implicit assumptions, terminology mismatches, locale rules, and missing edge cases before development starts.

## When to Use

- Receiving a client specification sheet, wireframe deck, or legacy system doc that must be handed off to an offshore engineering team.
- Translating high-context requirements where business rules, error states, or regulatory/locale defaults are implied rather than stated.
- Auditing terminology drift between client business vocabulary and engineering data models before sprint estimation.
- Do **not** use when authoring a greenfield product spec from user research (`prd-authoring` is a better fit) or designing internal system architecture and APIs (`rfc-technical-scoping` is a better fit).

## Inputs

- **Required**: Source specification artifact (spec sheet, screen transition doc, meeting notes, or ticket), target delivery team context, and target release scope.
- **Optional**: Existing domain glossary, legacy system behavior notes, locale/timezone/currency rules, and prior Q&A history.

## Step-by-Step Workflow

1. **Inventory source artifacts and scope boundaries**: List every input document, version/date, and screen or workflow in scope so engineers know the exact baseline.
2. **Extract implicit assumptions and unstated rules**: Read between the lines for hidden expectations around validation, permissions, character sets, date/currency formatting, and legacy parity.
3. **Map terminology and concept mismatches**: Build a bilingual-friendly English glossary aligning client business terms with engineering entities and UI labels to prevent silent misinterpretation.
4. **Catalog functional and edge-case gaps**: Classify each gap by severity (Blocker, Major, Minor), affected screen/API, and concrete engineering impact.
5. **Draft working assumptions and clarification triggers**: Pair each gap with a sensible default assumption and flag items that must move to a formal Q&A sheet before coding.
6. **Verify against the Quality Checklist**: Confirm every gap is concrete, traceable to a source section, and free of private client data or local paths.

## Output Template

```markdown
# Spec Gap Bridge: <Module / Feature Name>

- **BrSE Owner**: <Role / Name> | **Baseline Spec**: <Doc Title / Version> | **Updated**: YYYY-MM-DD

## 1. Scope & Source Baseline
- **In Scope**: <Screens, workflows, or APIs reviewed>
- **Out of Scope**: <Explicit exclusions>
- **Source Artifacts**: <Document name, section, and revision date>

## 2. Terminology & Concept Alignment
| Client Term | Engineering / System Term | Exact Meaning & Nuance | Source Ref |
|---|---|---|---|
| <Client label> | <Code / DB entity> | <Clarified business meaning> | <Section / Page> |

## 3. Implicit Assumptions Surfaced
| ID | Source Ref | Implicit Client Expectation | Risk if Misread | Proposed Default |
|---|---|---|---|---|
| A-01 | <Sec 2.1> | <Unstated rule, e.g., JST cutoff> | <Data mismatch> | <Explicit fallback> |
| A-02 | <Sec 3.4> | <Legacy behavior parity> | <UAT rejection> | <Confirm via Q&A> |

## 4. Spec Gaps & Edge Cases
| Gap ID | Severity | Area | Missing / Ambiguous Behavior | Engineering Impact | Action |
|---|---|---|---|---|---|
| G-01 | Blocker | <Screen / API> | <Empty state / validation rule> | <Blocks schema> | Escalate to Q&A |
| G-02 | Major | <Locale / Auth> | <Role permission boundary> | <Rework risk> | Propose default |
| G-03 | Major | <Error / Retry> | <Timeout or partial failure behavior> | <Silent data loss> | Escalate to Q&A |
| G-04 | Minor | <UI / Copy> | <Truncation or sorting order> | <Cosmetic rework> | Document default |

## 5. Cross-Border Translation & Context Notes
- **High-Context Phrases Decoded**: <e.g., 'Handle appropriately' -> explicit validation & fallback rule>
- **Numeric / Rounding Rules**: <Tax rounding, decimal precision, half-up vs. floor>
- **Audit & Logging Expectations**: <What client compliance expects recorded on state changes>

## 5. Locale, Compliance & Legacy Parity Checks
- **Date / Timezone / Currency**: <Explicit storage vs. display rules>
- **Character / Input Rules**: <Full-width/half-width, length limits, encoding>
- **Legacy Constraints**: <Existing behavior that must not break>

## 6. Readiness & Handoff Decision
- **Build-Ready Areas**: <Parts safe for engineering kickoff>
- **Blocked Areas**: <Items requiring client confirmation before coding>
- **Next Step**: <Hand off G-01..G-N to Q&A sheet with target reply date>
```

## Quality Checklist

- [ ] Every gap references a specific section, screen, or rule from the source specification.
- [ ] Terminology mismatches distinguish client business labels from engineering entities clearly.
- [ ] Implicit assumptions cover edge cases, error states, permissions, and locale/formatting rules.
- [ ] Blocker gaps are explicitly separated from build-ready areas so engineering does not guess.
- [ ] No private credentials, client PII, personal emails, or local machine paths appear in the output.

## Anti-Patterns

- **Literal word-for-word translation**: Translating text without surfacing unstated business rules or context.
- **Silent guessing by engineers**: Letting developers fill ambiguous spec gaps without logging assumptions for client confirmation.
- **Mixing architecture design into spec review**: Rewriting backend design instead of clarifying functional intent.
- **Unprioritized gap dumps**: Listing dozens of minor wording nitpicks alongside schema-blocking ambiguities.

## Next Skills

- `qna-clarification-sheet`: Turn Blocker and Major gaps into option-based client questions for one-reply approval.
- `decision-log-adr`: Record confirmed client rulings and trade-offs as durable project decisions.
- `acceptance-criteria`: Convert clarified requirements and edge cases into testable Given/When/Then criteria.
- `hou-ren-so-reporting`: Communicate spec-readiness status and schedule impacts to the client promptly.
