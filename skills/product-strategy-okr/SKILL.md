---
name: product-strategy-okr
description: Translates product vision into a 1-page strategy with explicit bets, non-bets, strategic trade-offs, and a measurable OKR tree with guardrail metrics. Use when setting annual or quarterly product direction, aligning leadership on strategic pillars, or cascading company goals into team OKRs. Do not use when prioritization-roadmap or opportunity-discovery is a better fit.
license: MIT
metadata:
  pack: pm
  roles:
    - pm
  version: "1.0.0"
---

# Product Strategy & OKRs

## Purpose

Turn high-level product vision into an actionable 1-page strategy and quarterly OKR tree. By naming explicit strategic bets, non-bets, trade-offs, and guardrail metrics, product teams avoid spread-thin roadmaps and align every squad on measurable outcomes rather than output checklists.

## When to Use

- Defining or refreshing an annual or half-year product strategy for a product line or platform.
- Translating executive business goals into quarterly team Objectives, Key Results, and health guardrails.
- Resolving competing strategic narratives by forcing explicit choices on target segments, bets, and non-bets.
- Do **not** use when scoring and sequencing individual backlog items (`prioritization-roadmap` is a better fit) or synthesizing user interviews into an opportunity tree (`opportunity-discovery` is a better fit).

## Inputs

- **Required**: Company or business-unit goals, target customer segment(s), current product baseline (key metrics and known bottlenecks), and planning horizon (quarter/half/year).
- **Optional**: Competitive landscape notes, revenue or retention targets, platform/architecture constraints, and prior-quarter OKR retrospective results.

## Step-by-Step Workflow

1. **Diagnose the strategic crux**: State the single biggest obstacle or leverage point between the current state and the target vision in 2-3 sentences, backed by baseline metrics or market evidence.
2. **Define 2-4 strategic pillars and explicit bets**: For each pillar, articulate the hypothesis ("If we invest in X, we expect Y because Z") and the primary customer segment it serves.
3. **Name explicit non-bets and trade-offs**: List attractive initiatives the team will deliberately decline this cycle and the "Even Over" trade-offs (e.g., activation depth even over new-market expansion) that guide daily decisions.
4. **Build the OKR tree**: Write 2-3 qualitative, inspiring Objectives paired with 2-4 quantitative, outcome-based Key Results each (baseline -> target -> timeframe). Exclude binary shipping tasks unless tied to an adoption outcome.
5. **Attach guardrail metrics and review cadence**: Pair every OKR with counter-metrics (e.g., latency, churn, support load, margin) so teams cannot game a Key Result at the expense of product health.
6. **Verify against the Quality Checklist**: Confirm that every bet has a matching non-bet, every KR has a baseline and target, and no sensitive internal data is leaked.

## Output Template

```markdown
# Product Strategy & OKRs: <Product / Area> (<Timeframe>)

- **Owner**: <PM Role / Name>
- **Status**: Draft | In Review | Baselined
- **Planning Horizon**: <e.g., H1 / Q3>

## 1. Strategic Diagnosis (The Crux)
- **Vision**: <1-sentence long-term customer state>
- **Current Baseline**: <Key metrics, strengths, and core constraint>
- **Strategic Crux**: <The single hardest problem or highest-leverage opportunity right now>

## 2. Strategic Bets & Explicit Non-Bets
| Pillar | Strategic Bet (Hypothesis) | Target Segment | Explicit Non-Bet (Out of Focus) |
|---|---|---|---|
| P1 | <If we do X, Y improves because Z> | <Segment> | <What we will NOT pursue> |
| P2 | <If we do A, B improves because C> | <Segment> | <What we will NOT pursue> |

## 3. Guiding Trade-Offs ("Even Over" Statements)
- <Priority A> **even over** <Priority B>
- <Priority C> **even over** <Priority D>

## 4. OKR Tree & Guardrail Metrics
### Objective 1: <Qualitative, outcome-focused objective>
- **KR 1.1**: Move <metric> from <baseline> to <target> by <date>
- **KR 1.2**: Move <metric> from <baseline> to <target> by <date>
- **Guardrails**: <Counter-metric >= threshold; e.g., p95 latency < 300ms, churn <= X%>

### Objective 2: <Qualitative, outcome-focused objective>
- **KR 2.1**: Move <metric> from <baseline> to <target> by <date>
- **KR 2.2**: Move <metric> from <baseline> to <target> by <date>
- **Guardrails**: <Counter-metric >= threshold>

## 5. Quarterly Scoring & Alignment Rules
- **Grading Scale**: 0.0-0.3 (Missed / diagnose crux), 0.4-0.6 (Progress / iterate), 0.7-1.0 (Achieved / raise bar).
- **Mid-Quarter Pivot Rule**: Adjust tactics freely; only revise a Key Result if the underlying strategic crux changes.
- **Cross-Team Dependency Signal**: Flag any KR requiring another org's roadmap commitment before quarter start.
- **Executive Escalation Path**: Review red KRs (<0.4 at mid-quarter) with sponsors to trade scope, not quality.

## 6. Key Risks & Review Cadence
- **Top Strategic Risk**: <Risk and early warning indicator>
- **Check-in Cadence**: <Weekly metric pulse, monthly bet review, quarterly grading>
```

## Quality Checklist

- [ ] Strategy fits on roughly one page and names a clear strategic crux backed by baseline evidence.
- [ ] Every strategic bet is paired with an explicit non-bet and at least two "Even Over" trade-offs.
- [ ] Key Results measure customer or business outcomes (with baseline and target), not feature-shipping checklists.
- [ ] Every Objective includes at least one guardrail metric to prevent metric gaming.
- [ ] No private credentials, personal emails, or local machine paths appear in the output.

## Anti-Patterns

- **Feature list disguised as strategy**: Listing 15 roadmap items without explaining the unifying diagnosis or what is being cut.
- **Output-only Key Results**: Writing "Launch feature X" instead of measuring adoption, retention, or conversion impact.
- **Zero trade-offs**: Claiming every segment and metric is top priority, leaving teams unable to make autonomous decisions.
- **Unguarded optimization**: Pushing top-of-funnel growth KRs without churn, quality, or unit-economics guardrails.

## Next Skills

- `opportunity-discovery`: Map the customer opportunities that can drive the chosen Key Results.
- `prioritization-roadmap`: Score and sequence concrete initiatives against these strategic pillars.
- `metrics-experimentation`: Build the full North Star and input-metric tree beneath the OKRs.
- `stakeholder-alignment-comms`: Package the 1-page strategy into an executive alignment brief.
