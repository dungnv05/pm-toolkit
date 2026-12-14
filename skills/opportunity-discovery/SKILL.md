---
name: opportunity-discovery
description: Synthesizes user research into a Teresa Torres Opportunity Solution Tree (OST), maps core assumptions, and designs lightweight validation tests before committing engineering effort. Use when exploring how to move a target outcome, synthesizing customer interviews, or testing risky product ideas cheaply. Do not use when stakeholder-discovery, competitive-battlecard, or prd-authoring is a better fit.
license: MIT
metadata:
  pack: pm
  roles:
    - pm
  version: "1.0.0"
---

# Opportunity Discovery

## Purpose

Bridge the gap between a target product outcome and a validated solution direction. Using Teresa Torres's Opportunity Solution Tree (OST), research synthesis, and assumption mapping, teams uncover unmet customer needs, compare multiple solution paths, and run fast, low-cost tests before writing full specifications.

## When to Use

- Exploring how to move a specific product outcome or Key Result when the right solution is still unknown.
- Synthesizing user interviews, support tickets, session recordings, or churn feedback into structured customer opportunities.
- Stress-testing candidate solutions by mapping desirability, viability, feasibility, and usability assumptions into lightweight experiments.
- Do **not** use when aligning internal sponsors and decision authority (`stakeholder-discovery` is a better fit), analyzing competitors (`competitive-battlecard` is a better fit), or writing a full delivery spec (`prd-authoring` is a better fit).

## Inputs

- **Required**: Target product outcome (single measurable metric), raw research evidence (interview notes, tickets, funnel drop-off data, or survey verbatims), and target user segment.
- **Optional**: Existing product constraints, prior experiment results, and candidate solution ideas already raised by the team.

## Step-by-Step Workflow

1. **Anchor on one target outcome**: State the single product outcome metric at the root of the OST so every opportunity branch stays tied to measurable impact.
2. **Synthesize research into customer opportunities**: Extract pain points, unmet needs, and desires phrased strictly from the user's perspective (never as disguised features). Group related items into parent and child opportunities with evidence counts.
3. **Prioritize one target opportunity**: Score candidate opportunities on customer impact, frequency/market reach, and strategic alignment, then select one branch to explore deeply.
4. **Brainstorm at least 3 distinct solutions**: Generate multiple contrasting ways to address the chosen opportunity so the team compares options instead of falling in love with the first idea.
5. **Map assumptions and design lightweight tests**: Break each leading solution into leap-of-faith assumptions (Desirability, Feasibility, Viability, Usability), rank by risk (importance x uncertainty), and design 1-3 day validation tests with explicit pass/fail thresholds.
6. **Verify against the Quality Checklist**: Confirm that opportunities are solution-free, evidence-backed, and free of private or local-path data.

## Output Template

```markdown
# Opportunity Discovery: <Target Outcome>

- **Owner**: <PM Role / Name>
- **Target Segment**: <User persona or cohort>
- **Research Window**: <Dates and sample size, e.g., 12 interviews + 80 tickets>

## 1. Opportunity Solution Tree (OST)
- **Outcome**: <Move metric X from baseline to target>
  - **Opp 1**: <Parent customer pain/need> (Evidence: <N sources>)
    - **Opp 1.1**: <Specific sub-opportunity> (Evidence: <N>)
      - **Sol 1.1a**: <Candidate solution A>
      - **Sol 1.1b**: <Candidate solution B>
      - **Sol 1.1c**: <Candidate solution C>
  - **Opp 2**: <Parent customer pain/need> (Evidence: <N sources>)

## 2. Opportunity Prioritization
| Opportunity | User Impact | Frequency / Reach | Strategic Fit | Decision |
|---|---|---|---|---|
| Opp 1.1 | High / Med / Low | <Estimate> | High / Med / Low | Target Now / Later / Drop |
| Opp 1.2 | High / Med / Low | <Estimate> | High / Med / Low | Target Now / Later / Drop |
| Opp 2 | High / Med / Low | <Estimate> | High / Med / Low | Target Now / Later / Drop |

## 3. Leap-of-Faith Assumption Map
| ID | Solution | Assumption | Type (D/F/V/U) | Risk (High/Med/Low) |
|---|---|---|---|---|
| A1 | Sol 1.1a | <Testable belief that must be true> | Desirability | High |
| A2 | Sol 1.1b | <Testable belief that must be true> | Feasibility | High |

## 4. Evidence Synthesis Notes
- **Top Recurring Signal**: <Theme heard across >=3 independent users or data slices>
- **Contradictory / Outlier Signal**: <Feedback that challenges the dominant hypothesis>
- **Segment Split**: <Where power users differ from new or churning users>
- **Confidence Level**: Low | Medium | High — <Rationale and sample coverage>

## 5. Lightweight Assumption Tests
| Assumption | Test Method | Sample & Duration | Pass Threshold | Next Action if Pass / Fail |
|---|---|---|---|---|
| A1 | <Fake door / prototype / concierge / data check> | <e.g., 10 users, 3 days> | <e.g., >=7/10 complete> | <Proceed to PRD / Pivot to Sol 1.1b> |
| A2 | <Technical spike / API feasibility check> | <e.g., 1 eng, 2 days> | <p95 < 250ms, no breaking schema> | <Greenlight / Simplify scope> |
| A3 | <Support/data log query> | <Last 30 days logs> | <Affects >=15% of active cohort> | <Prioritize / Deprioritize> |
```

## Quality Checklist

- [ ] Root of the OST is a single measurable product outcome, not a feature delivery milestone.
- [ ] Every opportunity is phrased as a customer pain, need, or desire with cited research evidence (no disguised solutions).
- [ ] At least 3 distinct candidate solutions are compared for the prioritized opportunity.
- [ ] High-risk assumptions have lightweight tests with explicit numeric pass/fail thresholds.
- [ ] No private credentials, personal emails, or local machine paths appear in the output.

## Anti-Patterns

- **Solutions disguised as opportunities**: Writing "Users need a dashboard filter" instead of "Users cannot isolate failed transactions without exporting CSVs."
- **Single-idea tunnel vision**: Jumping straight to one solution without comparing at least two alternatives.
- **Heavyweight validation**: Building a full production feature to test a desirability assumption that a 2-day clickable prototype could answer.
- **Unquantified test results**: Running user tests without pre-committed pass/fail thresholds, leading to confirmation bias.

## Next Skills

- `prd-authoring`: Turn the validated solution direction into a lean 12-section PRD.
- `competitive-battlecard`: Check how competitors solve the same customer opportunity.
- `metrics-experimentation`: Design a rigorous A/B experiment if quantitative rollout testing is needed.
- `prioritization-roadmap`: Score validated opportunities against competing roadmap bets.
- `stakeholder-alignment-comms`: Share discovery findings and test outcomes with sponsors.
- `decision-log-adr`: Record why a specific opportunity or solution branch was selected or dropped.
