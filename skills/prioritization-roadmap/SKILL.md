---
name: prioritization-roadmap
description: Scores and sequences candidate initiatives using RICE, ICE, MoSCoW, or Value-Effort frameworks into a Now-Next-Later roadmap with an explicit cut and trade-off narrative. Use when deciding what to build next, reconciling competing backlog requests, or communicating a quarterly roadmap. Do not use when product-strategy-okr or sprint-capacity-forecasting is a better fit.
license: MIT
metadata:
  pack: pm
  roles:
    - pm
  version: "1.0.0"
---

# Prioritization & Roadmap

## Purpose

Turn an overflowing backlog of requests into a transparent, defensible Now-Next-Later roadmap. By combining structured scoring (RICE, ICE, MoSCoW, or Value-Effort) with an explicit cut and trade-off narrative, product teams align stakeholders on what ships now, what waits, and what is deliberately cut.

## When to Use

- Ranking competing features, tech-debt investments, and customer requests for a quarterly or half-year planning cycle.
- Converting scored initiatives into a theme-based Now-Next-Later roadmap without false long-range date promises.
- Explaining *why* popular stakeholder requests were deferred or cut using transparent scoring inputs and capacity limits.
- Do **not** use when setting top-level annual vision and OKRs (`product-strategy-okr` is a better fit) or forecasting individual sprint velocity and PTO buffers (`sprint-capacity-forecasting` is a better fit).

## Inputs

- **Required**: Candidate initiatives list (5-20 items), strategic goals or OKRs to optimize for, rough effort/complexity estimates, and available team capacity envelope.
- **Optional**: Reach/impact data, customer commitment deadlines, technical dependency constraints, and preferred scoring model (RICE, ICE, MoSCoW, or Value-Effort).

## Step-by-Step Workflow

1. **Select the scoring model**: Choose RICE when reach and effort data are reasonably known, ICE for fast discovery/growth bets, MoSCoW for fixed-deadline releases, or Value-Effort for executive workshops. State the scoring scale upfront.
2. **Score every candidate with explicit assumptions**: Populate each factor (e.g., Reach, Impact, Confidence, Effort) and note the evidence basis for Confidence so high-ego guesses do not outscore validated bets.
3. **Apply strategic and dependency overrides transparently**: Adjust raw rank only for hard compliance/security mandates, critical-path dependencies, or strategic pillar balance—and document every override explicitly.
4. **Sequence into Now / Next / Later**: Place committed, scoped work in **Now** (high confidence), validated upcoming candidates in **Next** (medium confidence), and directional bets in **Later** (low confidence).
5. **Write the Cut & Trade-Off Narrative**: Explicitly list the top 3-5 "Not Now / Cut" items and explain what would have to be dropped if a stakeholder insists on pulling one in.
6. **Verify against the Quality Checklist**: Confirm math consistency, explicit confidence levels, and clean redaction hygiene.

## Output Template

```markdown
# Prioritization & Roadmap: <Product / Team> (<Horizon>)

- **Owner**: <PM Role / Name>
- **Scoring Model**: RICE | ICE | MoSCoW | Value-Effort
- **Strategic Anchor**: <Link or summary of active OKRs / pillars>

## 1. Scoring Matrix (Example: RICE)
*Formula: `(Reach * Impact * Confidence) / Effort`*

| Rank | Initiative | Reach | Impact (0.25-3) | Confidence (%) | Effort (PM-wks) | Score | Override / Note |
|---|---|---|---|---|---|---|---|
| 1 | <Initiative A> | <N/qtr> | 2 | 80% | 3 | <Calc> | Core OKR driver |
| 2 | <Initiative B> | <N/qtr> | 1 | 90% | 1.5 | <Calc> | Quick win |
| 3 | <Initiative C> | <N/qtr> | 3 | 50% | 8 | <Calc> | Needs discovery |

## 2. Now / Next / Later Roadmap
| Horizon | Theme / Initiative | Target Outcome | Confidence | Key Dependency |
|---|---|---|---|---|
| **Now** (Committed) | <Initiative A> | <Outcome> | High | <None or Team X> |
| **Now** (Committed) | <Initiative B> | <Outcome> | High | <None> |
| **Next** (Validating) | <Initiative C> | <Outcome> | Medium | <Discovery test> |
| **Later** (Directional) | <Initiative D> | <Outcome> | Low | <Platform v2> |

## 3. Capacity Allocation & Guardrails
| Investment Bucket | Target Share | Actual Share | Rationale |
|---|---|---|---|
| Core OKR Bets | <e.g., 60%> | <X%> | <Primary growth/retention focus> |
| Reliability / Tech Debt | <e.g., 25%> | <Y%> | <Keep p95 latency and bug load healthy> |
| Discovery / Spikes | <e.g., 15%> | <Z%> | <De-risk Next-horizon candidates> |

## 4. Re-Prioritization Triggers
- **Pull-In Rule**: Any urgent request entering Now must name the exact item displaced to Next.
- **Review Cadence**: Monthly roadmap pulse; full re-score each quarter.

## 5. Cut & Trade-Off Narrative ("What We Said No To")
- **Deferred / Cut**: <Initiative E> — *Reason*: Lower reach per effort week than Initiative A. *Trade-off*: Pulling this into Now requires displacing <Initiative B>.
- **Deferred / Cut**: <Initiative F> — *Reason*: Unvalidated demand (30% confidence). *Re-entry trigger*: Complete lightweight customer validation.
- **Deferred / Cut**: <Initiative G> — *Reason*: Blocked on upstream platform dependency until next quarter. *Re-entry trigger*: Dependency API GA.

## 6. Stakeholder Alignment & Sign-Off
- **Reviewers**: <Engineering Lead, Design Lead, GTM Lead, Executive Sponsor>
- **Decision Date**: YYYY-MM-DD
```

## Quality Checklist

- [ ] Scoring framework and scales are defined upfront and applied consistently across all candidates.
- [ ] Confidence scores reflect actual evidence quality, and any manual rank overrides are explicitly justified.
- [ ] Now-Next-Later horizons clearly distinguish committed work from validating and directional items.
- [ ] Cut & Trade-Off narrative names specific deferred items and the displacement cost of adding scope.
- [ ] No private credentials, personal emails, or local machine paths appear in the output.

## Anti-Patterns

- **Precision theater**: Treating RICE scores to two decimal places as objective truth when reach/impact inputs are wild guesses.
- **Feature-factory Gantt chart**: Committing exact calendar dates 9 months out for unvalidated "Later" bets.
- **Silent cuts**: Dropping stakeholder requests without naming them in a trade-off narrative, causing repeated escalations.
- **Zero capacity cap**: Putting 100% of ideas into "Now" without accounting for maintenance, bugs, and interrupts.

## Next Skills

- `prd-authoring`: Author full PRDs for the top "Now" initiatives.
- `stakeholder-alignment-comms`: Share the roadmap and cut narrative with executives and go-to-market teams.
- `sprint-capacity-forecasting`: Translate "Now" commitments into sprint-level capacity forecasts (PjM track).
