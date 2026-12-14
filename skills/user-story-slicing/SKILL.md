---
name: user-story-slicing
description: Splits large epics or PRDs into vertical INVEST user stories and a walking-skeleton-to-MVP story map with dependency-light slices. Use when breaking down approved scope into sprint-ready vertical increments or sequencing an MVP release. Do not use when acceptance-criteria or project-charter-wbs is a better fit.
license: MIT
metadata:
  pack: pm
  roles:
    - pm
  version: "1.0.0"
---

# User Story Slicing

## Purpose

Turn bulky epics or PRDs into thin, vertical, user-value slices that follow INVEST criteria (Independent, Negotiable, Valuable, Estimable, Small, Testable). By organizing slices on a story map from walking skeleton to MVP to iterative enhancements, teams ship verifiable value early and minimize cross-team blocking dependencies.

## When to Use

- Breaking an approved PRD or large epic into sprint-sized vertical user stories.
- Building a user story map that separates a thin end-to-end walking skeleton from MVP and post-MVP iterations.
- Reslicing oversized or horizontal ("build backend," "build UI") tickets into independent, demoable increments.
- Do **not** use when writing detailed Given/When/Then test scenarios for a single story (`acceptance-criteria` is a better fit) or building a multi-month waterfall WBS and project charter (`project-charter-wbs` is a better fit).

## Inputs

- **Required**: Approved PRD, epic summary, or target user journey; target persona(s); and definition of the smallest viable end-to-end outcome.
- **Optional**: Team sprint cadence, known technical dependencies, and release milestones.

## Step-by-Step Workflow

1. **Map the user backbone**: List the 4-7 high-level user activities in chronological order from entry to goal completion.
2. **Define the walking skeleton (Release 0)**: Identify the thinnest end-to-end vertical slice across the backbone that proves the core workflow works for one happy-path case.
3. **Slice vertically using standard patterns**: Split remaining scope by workflow step, business rule variation, data/input type, user role, happy-path vs. edge-case handling, or simple-before-optimized UX—never by architectural layer alone.
4. **Apply the INVEST and dependency check**: Ensure every story delivers observable user value, fits within 1-3 engineering days (or <= 1 sprint), and has minimal blocking dependencies on other stories.
5. **Group into release bands**: Organize slices into Walking Skeleton, MVP (minimum lovable/shippable release), and Iteration 2+ enhancements, noting what is explicitly deferred.
6. **Verify against the Quality Checklist**: Confirm zero horizontal-only stories, clear slice rationale, and clean hygiene.

## Output Template

```markdown
# Story Map & Vertical Slices: <Epic / Initiative Name>

- **Owner**: <PM Role / Name>
- **Source Spec**: <PRD or Epic reference>
- **Target Release**: <Walking Skeleton -> MVP -> Iteration 2>

## 1. User Journey Backbone
1. <Activity 1> -> 2. <Activity 2> -> 3. <Activity 3> -> 4. <Activity 4>

## 2. Release Band Summary
- **Walking Skeleton (R0)**: <Thinnest end-to-end vertical path proving core flow>
- **MVP (R1)**: <Minimum complete experience safe for external customers>
- **Iteration 2+ (R2)**: <High-value enhancements, edge automations, and scale-ups>

## 3. Vertical Story Backlog
| ID | Release | Backbone Step | Story ("As a..., I want..., so that...") | Slicing Pattern | Dependencies | Size |
|---|---|---|---|---|---|---|
| US-01 | R0 | <Activity 1> | As a <persona>, I want <action>, so that <value>. | Happy path | None | S |
| US-02 | R0 | <Activity 2> | As a <persona>, I want <action>, so that <value>. | Simple UI | US-01 | S |
| US-03 | R1 | <Activity 2> | As a <persona>, I want <action>, so that <value>. | Business rule | US-02 | M |
| US-04 | R2 | <Activity 3> | As a <persona>, I want <action>, so that <value>. | Optimization | US-03 | S |

## 4. INVEST & Dependency Risk Check
| Risk / Dependency | Affected Stories | Mitigation / Decoupling Strategy | Owner |
|---|---|---|---|
| <External API or design dependency> | <US-02, US-03> | <Stub contract / feature flag / parallel mock> | <Role> |
| <Data migration or permissions> | <US-03> | <Default role scope in R0, full RBAC in R1> | <Role> |

## 5. Definition of Ready (Slice Gate)
- [ ] Slice has a single user-visible outcome and fits within one sprint.
- [ ] Happy path and at least one failure/empty state are noted for QA handoff.
- [ ] Any external dependency has a stub or decoupling plan before sprint start.

## 6. Explicitly Deferred Scope
- <Deferred capability 1 and why it waits for R2+>
- <Deferred capability 2 and why it waits for R2+>
- <Deferred capability 3 and why it waits for R2+>

## 7. Sprint Handoff & Demo Plan
- **Walking Skeleton Demo**: <Date / milestone when R0 end-to-end flow is demoed>
- **MVP Acceptance Gate**: <QA sign-off, telemetry verified, zero P0/P1 defects>
- **Story Refinement Owner**: <PM + Tech Lead>
```

## Quality Checklist

- [ ] Every story is a vertical slice delivering observable user or operational value (no standalone "build DB" or "build API" stories unless explicitly justified as a spike).
- [ ] Every story passes INVEST criteria and is sized small enough to finish within a single sprint.
- [ ] Walking Skeleton (R0) traverses the core end-to-end journey before adding secondary rules or polish.
- [ ] Dependencies between stories are explicit and minimized so multiple engineers can work in parallel.
- [ ] No private credentials, personal emails, or local machine paths appear in the output.

## Anti-Patterns

- **Horizontal layer slicing**: Splitting an epic into "Database ticket," "Backend ticket," and "Frontend ticket" that deliver zero testable user value until all three merge.
- **Hidden epic masquerading as a story**: Writing "As a user, I want full reporting" that actually spans 4 sprints.
- **Premature edge-case bloat**: Packing rare admin controls or bulk-import flows into the walking skeleton.
- **Orphaned stories**: Listing stories without showing which backbone step or release band they belong to.

## Next Skills

- `acceptance-criteria`: Add detailed Given/When/Then scenarios and edge cases to each sliced story.
- `sprint-capacity-forecasting`: Fit the prioritized story slices into realistic sprint capacity (PjM track).
- `prioritization-roadmap`: Re-sequence release bands if capacity or business priorities shift.
