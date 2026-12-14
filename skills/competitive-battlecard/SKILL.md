---
name: competitive-battlecard
description: Builds evidence-backed competitor teardowns, differentiation matrices, objection-handling scripts, feature-gap reality checks, and sales/GTM battlecards. Use when positioning against specific rivals, equipping sales and CS teams for competitive deals, or auditing perceived versus real feature gaps. Do not use when opportunity-discovery or pricing-packaging-monetization is a better fit.
license: MIT
metadata:
  pack: pm
  roles:
    - pm
  version: "1.0.0"
---

# Competitive Battlecard

## Purpose

Replace anecdotal competitor panic with structured, evidence-backed competitive intelligence. This skill produces concise teardowns, honest feature-gap reality checks, crisp differentiation positioning, and field-ready sales/GTM battlecards that help teams win deals without chasing feature parity.

## When to Use

- Preparing sales, solutions engineering, or GTM teams to handle recurring competitive deals and buyer objections.
- Conducting a structured teardown of 1-3 direct or substitute competitors using public docs, release notes, reviews, and win/loss data.
- Running a feature-gap reality check when stakeholders demand parity with a rival's announcement.
- Do **not** use when synthesizing primary user research into customer opportunities (`opportunity-discovery` is a better fit) or redesigning your own pricing tiers and value metrics (`pricing-packaging-monetization` is a better fit).

## Inputs

- **Required**: Our product positioning and target ICP, 1-3 named competitors (or status-quo substitute), and available evidence (public product docs, pricing pages, review themes, or win/loss notes).
- **Optional**: Recent competitive deal objections, sales call transcripts (sanitized), and internal roadmap context.

## Step-by-Step Workflow

1. **Scope the competitive frame**: Name the exact buyer persona, deal segment, and competitor(s) being compared. Distinguish direct rivals from status-quo substitutes (e.g., spreadsheets or in-house scripts).
2. **Conduct an evidence-backed teardown**: Summarize each competitor's ICP, core workflow strengths, known weaknesses, and packaging model using verifiable sources. Tag any unverified claim as an assumption.
3. **Run a feature-gap reality check**: Separate "table-stakes gaps that lose deals" from "checkbox noise" and "differentiators where we win." Recommend whether to build, partner, reframe, or ignore each gap.
4. **Craft positioning and win themes**: Write 3 crisp "Why We Win" pillars and 2-3 honest "Where They Win / Landmines" notes so field teams are never blindsided.
5. **Write objection-handling and trap-setting scripts**: For each top buyer objection, provide a 3-part response (Acknowledge -> Reframe with proof -> Discovery question that exposes the rival's weakness).
6. **Verify against the Quality Checklist**: Confirm all claims are factual, non-disparaging, date-stamped, and free of confidential or local-path data.

## Output Template

```markdown
# Competitive Battlecard: <Our Product> vs. <Competitor Name>

- **Owner**: <PM / PMM Role>
- **Target Segment / ICP**: <Segment>
- **Last Verified**: YYYY-MM-DD

## 1. Quick Snapshot
- **Competitor Positioning**: <1-sentence summary of how they pitch>
- **Where We Win**: <Top 2-3 decisive advantages>
- **Where They Win**: <Honest 1-2 strengths or ideal buyer fits>
- **Kill / Disqualify Signal**: <When NOT to chase a deal against them>

## 2. Differentiation & Feature-Gap Reality Check
| Capability / Dimension | Our Product | Competitor | Deal Impact | Recommended Action |
|---|---|---|---|---|
| <Capability 1> | <Strong / Partial / None> | <Strong / Partial / None> | High / Med / Low | Lead with it / Reframe / Close gap / Ignore |
| <Capability 2> | <Status> | <Status> | High / Med / Low | <Action> |

## 3. Top Buyer Objections & Field Responses
### Objection 1: "<Exact buyer pushback>"
- **Acknowledge**: <Validate the buyer's concern without bashing>
- **Reframe + Proof**: <Shift to the outcome that matters + concrete proof point>
- **Trap-Setting Question**: "<Question that surfaces competitor's hidden cost or limit>"

### Objection 2: "<Exact buyer pushback>"
- **Acknowledge**: <Response>
- **Reframe + Proof**: <Response>
- **Trap-Setting Question**: "<Question>"

## 4. Landmines & Discovery Questions
- **Ask Early**: "<Question that anchors the buyer on our core differentiator>"
- **Watch Out For**: <Competitor pricing discount, lock-in bundle, or vaporware promise>
- **Proof Asset to Share**: <Case study, benchmark, or interactive sandbox link>
- **Win/Loss Trend**: <Last-quarter win rate and top recurring loss reason>

## 5. Evidence Sources & Refresh Triggers
- **Sources**: <Public docs, changelog dates, anonymized win/loss count>
- **Refresh Trigger**: <Major competitor release, pricing shift, or quarterly review>
- **Field Feedback Channel**: <Where sales/CS submit new competitor sightings or objections>

## 6. Quick-Reference Elevator Positioning
- **For** <target ICP> **who** <core pain>, **our product** <key differentiator> **unlike** <competitor>, **which** <competitor limitation>.
```

## Quality Checklist

- [ ] Every competitor claim is backed by a verifiable public source or explicitly labeled as unverified.
- [ ] Feature-gap reality check distinguishes deal-losing gaps from parity noise with a clear action per gap.
- [ ] Battlecard includes honest "Where They Win" notes alongside "Why We Win" themes.
- [ ] Objection scripts are concise, non-disparaging, and include concrete proof points and discovery questions.
- [ ] No private credentials, customer PII, or local machine paths appear in the output.

## Anti-Patterns

- **Feature-parity panic**: Treating every competitor checkbox as a P0 roadmap item regardless of win/loss evidence.
- **Cheerleading without honesty**: Claiming our product wins on every dimension, causing sales reps to lose credibility on calls.
- **Unverified rumor mills**: Presenting hearsay as fact without dates or sources.
- **Stale battlecards**: Publishing a teardown with no verification date or refresh trigger.

## Next Skills

- `gtm-release-readiness`: Incorporate competitive talk tracks into internal launch enablement.
- `pricing-packaging-monetization`: Re-evaluate packaging if competitive teardowns reveal a structural pricing disadvantage.
- `prioritization-roadmap`: Score any validated table-stakes gaps against other roadmap bets.
