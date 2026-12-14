---
name: gtm-release-readiness
description: Coordinates Go-To-Market (GTM) launch readiness including T1/T2/T3 launch tiering, customer release notes, internal enablement, go/no-go checks, and 14/30-day post-launch reviews. Use when preparing a customer-facing feature or product launch across product, marketing, sales, and support. Do not use when migration-cutover-runbook or delivery-governance-retro is a better fit.
license: MIT
metadata:
  pack: pm
  roles:
    - pm
  version: "1.0.0"
---

# GTM & Release Readiness

## Purpose

Ensure customer-facing launches land smoothly across product, marketing, sales, support, and customer success. By assigning an explicit launch tier (T1/T2/T3), aligning customer release notes and internal enablement, verifying go/no-go readiness, and scheduling 14/30-day post-launch reviews, teams turn code deployments into adopted product launches.

## When to Use

- Preparing a customer-facing feature, pricing change, or new product launch that requires cross-functional GTM coordination.
- Determining the right launch tier (T1 major, T2 standard, T3 minor/silent) so launch effort matches customer impact.
- Drafting customer-facing release notes, internal sales/support enablement, and a 14/30-day post-launch adoption review plan.
- Do **not** use when authoring low-level infrastructure/database cutover runbooks (`migration-cutover-runbook` is a better fit) or running internal sprint/delivery retrospectives (`delivery-governance-retro` is a better fit).

## Inputs

- **Required**: Feature/release summary (PRD or changelog), target audience/segment, planned GA date, and key customer benefit.
- **Optional**: Beta feedback, known limitations, pricing/packaging impact, competitive talk tracks, and support/docs owners.

## Step-by-Step Workflow

1. **Assign the launch tier (T1 / T2 / T3)**:
   - **T1 (Major)**: New product, major tier change, or headline capability -> full external campaign, press/blog, sales/CS training, executive sign-off.
   - **T2 (Standard)**: Meaningful workflow upgrade -> changelog/release notes, in-app announcement, help-center docs, async internal brief.
   - **T3 (Minor)**: Small UX polish or bug fix -> changelog entry only, no campaign overhead.
2. **Build the cross-functional readiness checklist**: Assign a single owner and due date for Product, Engineering/QA, Docs, Support/CS, Sales/Marketing, and Legal/Billing (as required by tier).
3. **Draft customer-facing release notes**: Lead with customer value ("What's new" and "Why it matters"), state who gets access and how to enable it, and note any known limitations clearly.
4. **Prepare internal enablement**: Give Support and Sales a 1-page brief covering target persona, demo/walkthrough steps, top 3 FAQs, escalation path, and rollback/known-issue guidance.
5. **Define go/no-go criteria and 14/30-day post-launch review**: Set explicit launch gates (telemetry live, docs published, zero P0 bugs) and schedule 14-day (early friction/bugs) and 30-day (adoption vs. PRD target) check-ins.
6. **Verify against the Quality Checklist**: Confirm tier-appropriate scope, clear owners, and clean redaction hygiene.

## Output Template

```markdown
# GTM Release Readiness: <Release Name>

- **Owner**: <PM / PMM Role>
- **Launch Tier**: T1 (Major) | T2 (Standard) | T3 (Minor)
- **Target GA Date**: YYYY-MM-DD | **Target Segment**: <Audience>

## 1. Cross-Functional Readiness Checklist
| Workstream | Deliverable | Owner | Due Date | Status |
|---|---|---|---|---|
| Product / Telemetry | Dashboard & funnel events verified | <Role> | YYYY-MM-DD | Ready / Pending |
| Engineering / QA | Zero P0/P1 blockers, feature flag tested | <Role> | YYYY-MM-DD | Ready / Pending |
| Docs / Help Center | User guide & migration notes published | <Role> | YYYY-MM-DD | Ready / Pending |
| Support / CS | FAQ, macros, and escalation path live | <Role> | YYYY-MM-DD | Ready / Pending |
| Sales / Marketing | Release notes, in-app banner, talk track | <Role> | YYYY-MM-DD | Ready / Pending |

## 2. Customer Release Notes Draft
- **Headline**: <Outcome-focused title>
- **What's New & Why It Matters**: <2-3 plain-language sentences>
- **How to Get Started**: <Steps or eligibility / plan availability>
- **Known Limitations**: <Honest boundary or N/A>

## 3. Internal Enablement Brief (Sales & Support)
- **Who Cares**: <Persona and trigger>
- **Top 3 FAQs**: <Q1/A1, Q2/A2, Q3/A3>
- **Escalation / Rollback**: <Where to file bugs and flag rollback owner>

## 4. Launch Communications & Channel Plan
| Channel | Audience | Message Focus | Owner | Publish Date |
|---|---|---|---|---|
| In-App / Changelog | Active users | Quick-start value & link to guide | <Role> | YYYY-MM-DD |
| Internal Slack / Brief | Sales, CS, Support | Demo steps, FAQs, escalation path | <Role> | YYYY-MM-DD |
| Customer Email / Blog | T1 target segment | Problem solved, proof, and CTA | <Role> | YYYY-MM-DD |

## 5. Go/No-Go & Post-Launch Review Plan
- **Go/No-Go Gate**: <Date/time; required approvers; hard blockers>
- **Day-14 Check**: Review adoption pulse, support ticket volume, and guardrail metrics.
- **Day-30 Review**: Compare actuals vs. PRD targets; decide iterate, expand, or sunset.
- **Launch Retrospective Owner**: <PM / PMM Role> — capture 2 keep / 2 improve actions for next release.
```

## Quality Checklist

- [ ] Launch tier (T1/T2/T3) is explicitly assigned and checklist scope matches that tier.
- [ ] Every readiness workstream has a single owner, due date, and verifiable status.
- [ ] Customer release notes lead with user benefit and clearly state eligibility and limitations.
- [ ] Internal enablement includes FAQs and a clear bug/rollback escalation path.
- [ ] 14-day and 30-day post-launch review owners and metrics are scheduled.
- [ ] No private credentials, personal emails, or local machine paths appear in the output.

## Anti-Patterns

- **Treating every release as T1**: Burning marketing and sales bandwidth on minor tweaks while diluting major launches.
- **Surprise launches**: Shipping customer-visible changes before Support and Docs know they exist.
- **Jargon-heavy release notes**: Copying internal Jira ticket titles instead of explaining customer value.
- **Ship-and-forget**: Closing the launch checklist on GA day without 14/30-day adoption and support reviews.

## Next Skills

- `metrics-experimentation`: Analyze 14/30-day post-launch adoption and guardrail readouts.
- `competitive-battlecard`: Update sales battlecards if the launch closes a competitive gap or creates a new differentiator.
- `stakeholder-alignment-comms`: Send the post-launch executive readout to sponsors.
