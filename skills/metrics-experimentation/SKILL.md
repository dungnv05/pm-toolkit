---
name: metrics-experimentation
description: Designs North Star and input-metric trees, funnel and cohort diagnostics, A/B experiment specs with hypothesis, MDE, and guardrails, and structured launch readouts. Use when defining product telemetry, diagnosing funnel drop-offs, or running controlled product experiments. Do not use when eng-program-metrics or prd-authoring is a better fit.
license: MIT
metadata:
  pack: pm
  roles:
    - pm
  version: "1.0.0"
---

# Metrics & Experimentation

## Purpose

Establish rigorous, decision-oriented product measurement. This skill connects a North Star metric to actionable input-metric trees, structures funnel and cohort diagnostics, specifies statistically sound A/B experiments (hypothesis, MDE, sample size, guardrails), and produces clear ship/iterate/rollback launch readouts.

## When to Use

- Defining a product's North Star metric and its underlying acquisition, activation, engagement, retention, and monetization input tree.
- Diagnosing a conversion drop, retention dip, or cohort divergence using structured funnel and segmentation checks.
- Writing a pre-registered A/B experiment spec or post-experiment readout before deciding to ship or roll back.
- Do **not** use when tracking engineering delivery metrics like DORA or SLOs (`eng-program-metrics` is a better fit) or authoring full functional product requirements (`prd-authoring` is a better fit).

## Inputs

- **Required**: Product goal or hypothesis being measured/tested, primary metric baseline, and available traffic or cohort volume.
- **Optional**: Funnel step definitions, historical variance/conversion rates, instrumentation schema, and prior experiment results.

## Step-by-Step Workflow

1. **Build the North Star & input-metric tree**: Name one North Star metric that captures delivered customer value, then decompose it into 3-5 controllable input metrics (breadth, depth, frequency, efficiency) and health guardrails.
2. **Run funnel & cohort diagnostics (when investigating)**: Map step-by-step conversion rates, segment by key cohorts (new vs. returning, platform, plan, acquisition channel), and isolate the highest-leverage drop-off.
3. **Specify the A/B experiment**: Write a falsifiable hypothesis ("If we change X for segment Y, primary metric Z will move by >= MDE because W"), randomization unit, traffic split, minimum detectable effect (MDE), sample size / duration estimate, and SRM (sample ratio mismatch) check.
4. **Set guardrail metrics and decision rules**: Define non-negotiable guardrails (e.g., error rate, latency, revenue per user, unsubscribe rate) and pre-commit to Ship / Iterate / Rollback criteria before peeking at results.
5. **Produce the launch readout**: Summarize experiment validity (SRM, exposure, novelty effects), primary and guardrail deltas with confidence intervals, segment insights, and the final recommendation.
6. **Verify against the Quality Checklist**: Confirm pre-committed decision rules, valid statistical framing, and clean redaction hygiene.

## Output Template

```markdown
# Metrics & Experiment Spec: <Experiment / Area Name>

- **Owner**: <PM / Analytics Role>
- **Status**: Design | Running | Readout Complete
- **North Star Metric**: <Customer value metric>

## 1. Input-Metric Tree
- **North Star**: <Metric>
  - **Input 1 (Activation)**: <Metric & definition>
  - **Input 2 (Engagement / Depth)**: <Metric & definition>
  - **Input 3 (Retention / Frequency)**: <Metric & definition>
  - **Guardrails**: <Latency, error rate, churn, support tickets>

## 2. Funnel / Cohort Diagnostic (If Applicable)
| Step / Cohort | Volume | Conversion / Retention | Drop-Off Hypothesis |
|---|---|---|---|
| <Step 1 -> Step 2> | <N> | <X%> | <Root cause to test> |
| <Step 2 -> Step 3> | <N> | <X%> | <Root cause to test> |
| <Cohort A vs. Cohort B> | <N> | <X% vs. Y%> | <Segment divergence driver> |

## 3. A/B Experiment Design
- **Hypothesis**: If we <change>, then <primary metric> for <segment> will increase by >= <MDE> because <mechanism>.
- **Randomization Unit & Split**: <User / Account / Session>, <50/50 control vs. treatment>
- **Primary Metric**: <Exact formula & attribution window>
- **Guardrail Metrics**: <Metric 1 (no regression > X%), Metric 2>
- **Power & Duration**: Baseline <X%>, MDE <Y%>, 80% power, alpha 0.05 -> ~<N> units/arm (~<D> days, min 1-2 full weekly cycles)

## 4. Instrumentation & QA Checklist
- [ ] Exposure event fires at the exact point of treatment divergence (avoid dilution).
- [ ] Primary and guardrail events are verified in staging and production telemetry.
- [ ] Exclusion rules (internal staff, bots, overlapping experiments) are configured.
- [ ] Dashboard alert is wired for guardrail regressions during the first 48 hours.

## 5. Pre-Committed Decision Rules & Readout
- **Ship**: Primary metric >= MDE (p < 0.05) AND zero guardrail regressions AND SRM check passed.
- **Iterate / Rollback**: Neutral/negative primary OR any guardrail breach.
- **Readout Summary** *(complete post-test)*:
  - **Validity**: SRM <Pass/Fail>, exposure coverage <X%>, novelty check <Stable/Decaying>
  - **Primary Delta**: <+X% (95% CI: [L, U], p = ...)>
  - **Guardrails**: <All Pass / Breach details>
  - **Segment Notes**: <Key cohort differences>
  - **Final Decision**: Ship / Iterate / Rollback — <1-line rationale>
```

## Quality Checklist

- [ ] North Star metric reflects delivered customer value, not vanity pageviews.
- [ ] Experiment hypothesis is falsifiable with a single primary metric, explicit MDE, and randomization unit.
- [ ] Duration covers at least one full weekly cycle and includes an SRM validity check.
- [ ] Guardrail metrics and Ship/Iterate/Rollback rules are pre-committed before reading results.
- [ ] No private credentials, user PII, or local machine paths appear in the output.

## Anti-Patterns

- **Peeking and early stopping**: Calling a winner on day 2 when p-value briefly dips below 0.05.
- **Metric soup**: Listing 8 "primary" metrics so any random green number can be declared a win.
- **Ignoring SRM or novelty effects**: Shipping results from a broken assignment split or short-lived curiosity spike.
- **Unpowered tests**: Running an A/B test on traffic too small to detect a realistic MDE instead of using qualitative validation.

## Next Skills

- `gtm-release-readiness`: Roll out a winning experiment to 100% with release notes and post-launch checks.
- `decision-log-adr`: Log the final ship, iterate, or rollback decision for future teams.
- `opportunity-discovery`: Investigate why a failed hypothesis did not move the target metric.
