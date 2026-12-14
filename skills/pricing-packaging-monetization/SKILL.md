---
name: pricing-packaging-monetization
description: Designs SaaS or product pricing tiers, value metrics, Good-Better-Best packaging boundaries, willingness-to-pay (WTP) hypotheses, and unit-economics guardrails. Use when launching monetization, restructuring tiers, or testing price and packaging changes. Do not use when competitive-battlecard or metrics-experimentation is a better fit.
license: MIT
metadata:
  pack: pm
  roles:
    - pm
  version: "1.0.0"
---

# Pricing, Packaging & Monetization

## Purpose

Align how a product captures value with how customers receive value. This skill structures value-metric selection, Good-Better-Best tiering, feature-gating fences, willingness-to-pay (WTP) hypotheses, and unit-economics guardrails so monetization changes grow net revenue retention without triggering avoidable churn or margin erosion.

## When to Use

- Introducing paid plans or monetization for a new product or freemium offering.
- Restructuring existing tiers, seat/usage value metrics, add-ons, or enterprise packaging fences.
- Preparing a monetization proposal with WTP test hypotheses, migration rules, and gross-margin guardrails for leadership review.
- Do **not** use when building a sales battlecard against rivals (`competitive-battlecard` is a better fit) or designing general product funnel A/B tests (`metrics-experimentation` is a better fit).

## Inputs

- **Required**: Target customer segments, core product capabilities, current pricing/packaging baseline (if any), and primary monetization goal (e.g., conversion, expansion, ARPU, or margin).
- **Optional**: Variable cost drivers (compute, AI tokens, support), churn/downgrade data, competitor pricing anchors, and sales discounting patterns.

## Step-by-Step Workflow

1. **Choose the primary value metric**: Identify the unit that scales naturally with customer value (e.g., active seats, tracked workspaces, usage volume, or revenue processed) and verify it is easy to understand, predictable to budget, and aligned with cost drivers.
2. **Design Good-Better-Best packaging tiers**: Map 3-4 clear tiers (e.g., Free/Starter, Pro/Growth, Business/Enterprise) to distinct buyer personas, naming the exact upgrade trigger ("fence") between adjacent tiers.
3. **Formulate WTP and price-point hypotheses**: State target price bands and billing cadence (monthly vs. annual discount) alongside testable willingness-to-pay hypotheses (e.g., Van Westendorp survey, sales quote tests, or packaged add-on pilots).
4. **Check unit-economics guardrails**: Model gross margin, payback/LTV:CAC impact, and high-usage edge cases (e.g., heavy API/AI consumers) to ensure no tier is structurally unprofitable.
5. **Define grandfathering and rollout mechanics**: Specify how existing customers are handled (grandfathered, time-boxed notice, or feature-upgrade migration) and flag billing/entitlement dependencies.
6. **Verify against the Quality Checklist**: Confirm clear tier fences, validated unit-economics guardrails, and clean redaction hygiene.

## Output Template

```markdown
# Pricing & Packaging Proposal: <Product Name>

- **Owner**: <PM / Monetization Role>
- **Monetization Goal**: <e.g., Increase net dollar retention / improve free-to-paid conversion>
- **Primary Value Metric**: <e.g., Active seats / usage units> — *Rationale*: <Why it scales with value>

## 1. Good-Better-Best Packaging Matrix
| Dimension | Free / Starter | Pro / Growth (Good-Better) | Enterprise (Best) |
|---|---|---|---|
| **Target Buyer** | <Persona> | <Persona> | <Persona> |
| **Price Hypothesis** | $0 | $<X> / <unit> / mo | Custom / $<Y> / <unit> / mo |
| **Core Capabilities** | <Included> | <Everything in Starter + ...> | <Everything in Pro + ...> |
| **Upgrade Fence** | <Limit or gate> | <Collaboration / workflow gate> | <SSO, audit logs, SLA, custom limits> |
| **Add-Ons** | <None> | <Optional usage pack> | <Dedicated support / compliance pack> |

## 2. Willingness-to-Pay (WTP) Hypotheses & Validation
| ID | Hypothesis | Validation Method | Target Signal |
|---|---|---|---|
| WTP-1 | <Segment B will pay $X for Feature Y> | <Van Westendorp / sales quote pilot> | <e.g., >=25% accept at $X> |
| WTP-2 | <Annual 20% discount lifts annual mix> | <Checkout framing test> | <e.g., Annual share >=40%> |

## 3. Unit-Economics Guardrails
- **Variable Cost Driver**: <Compute / storage / API / support cost per unit>
- **Gross Margin Floor**: <e.g., >=75% per tier, including 95th-percentile heavy users>
- **Abuse / Overage Policy**: <Soft cap + upgrade prompt / overage rate / hard cap>

## 4. Discounting & Approval Guardrails
- **Self-Serve Annual Discount**: <e.g., 15-20% for annual prepay>
- **Sales Discretionary Band**: <e.g., up to 15% with VP/Finance approval above threshold>
- **Entitlement & Billing Check**: <Verify metering, proration, and downgrade behavior before launch>
- **Competitive Anchor Check**: <How total cost of ownership compares at median and enterprise scale>

## 5. Existing-Customer Migration & Risks
- **Migration Policy**: <Grandfathering / 60-day notice / opt-in upgrade>
- **Top Risk & Mitigation**: <e.g., Churn spike among legacy users -> staged cohort communication>
- **Billing & Revenue Ops Readiness**: <SKU setup, invoice text, tax/proration test in sandbox>
- **30/60/90-Day Monetization Checkpoints**:
  - **Day 30**: Checkout conversion, upgrade funnel friction, and support ticket volume.
  - **Day 60**: Discounting discipline, annual mix share, and expansion velocity.
  - **Day 90**: Net dollar retention, gross margin by tier, and legacy churn impact.
```

## Quality Checklist

- [ ] Primary value metric scales with customer value, is easy to explain, and aligns with variable cost drivers.
- [ ] Every tier maps to a distinct buyer persona with crisp, non-overlapping upgrade fences.
- [ ] Price points are framed as testable WTP hypotheses with concrete validation methods.
- [ ] Unit-economics guardrails verify gross margin even for heavy-usage cohorts.
- [ ] No private credentials, confidential customer contracts, or local machine paths appear in the output.

## Anti-Patterns

- **Arbitrary feature gating**: Locking core activation features behind Enterprise, killing free-to-paid conversion.
- **Unpredictable usage bills**: Choosing a value metric customers cannot forecast or control, causing bill shock and churn.
- **Cost-blind AI/usage tiers**: Offering "unlimited" high-variable-cost features without overage caps or margin checks.
- **Surprise price hikes**: Changing pricing for existing customers without a clear grandfathering or migration communication plan.

## Next Skills

- `decision-log-adr`: Record the final pricing/packaging decision and approved grandfathering policy.
- `gtm-release-readiness`: Coordinate billing updates, customer comms, and sales enablement for the pricing launch.
- `competitive-battlecard`: Equip sales with value-based pricing talk tracks against rivals.
- `stakeholder-alignment-comms`: Align finance, sales, and executive sponsors on packaging trade-offs.
- `metrics-experimentation`: Instrument checkout conversion, expansion, and churn guardrail tracking.
