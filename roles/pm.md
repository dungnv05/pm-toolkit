# Product Manager (PM) Role Guide

**Pack ID:** `pm` (+ `core`)  
**Catalog Source:** [roles/manifest.json](./manifest.json)

## Role Scope

The **Product Manager (PM)** owns **what** to build and **why**: aligning customer opportunities with business outcomes, writing crisp requirements, slicing vertical user stories, prioritizing trade-offs, designing pricing and monetization, and validating impact through experimentation and launch readiness.

## Included Skills (13 Total: 4 Core + 9 PM)

### Core Shared Skills (`core`)
| Skill ID | Status | Focus |
|---|---|---|
| `stakeholder-discovery` | `planned` | Map stakeholders, incentives, and decision authority |
| `stakeholder-alignment-comms` | `planned` | Build Power x Interest maps, RACI alignment, escalations, and executive briefs |
| `decision-log-adr` | `planned` | Record DACI/RAPID product and program decisions alongside lightweight ADRs |
| `acceptance-criteria` | `planned` | Write testable acceptance criteria and edge cases |

### PM Pack Skills (`pm`)
| Skill ID | Status | Focus |
|---|---|---|
| `product-strategy-okr` | `planned` | Translate vision into quarterly OKRs and north-star metrics |
| `opportunity-discovery` | `planned` | Synthesize user research into opportunity solution trees |
| `competitive-battlecard` | `planned` | Build competitor teardowns, positioning matrices, and sales enablement battlecards |
| `prd-authoring` | `planned` | Author lean, evidence-backed PRDs with clear non-goals |
| `user-story-slicing` | `planned` | Split epics into vertical INVEST stories and story maps before acceptance criteria |
| `prioritization-roadmap` | `planned` | Score and sequence initiatives (RICE/WSJF) into a roadmap |
| `pricing-packaging-monetization` | `planned` | Design pricing tiers, value metrics, packaging boundaries, and unit-economics checks |
| `metrics-experimentation` | `planned` | Design KPI trees, A/B hypotheses, and rollout guardrails |
| `gtm-release-readiness` | `planned` | Coordinate launch checklists, enablement, and post-launch checks |

## Recommended Workflow Chains

1. **Discovery to Delivery**: `stakeholder-discovery` -> `opportunity-discovery` -> `prd-authoring` -> `user-story-slicing` -> `acceptance-criteria`
2. **Strategy & Monetization**: `product-strategy-okr` -> `competitive-battlecard` -> `pricing-packaging-monetization` -> `prioritization-roadmap` -> `decision-log-adr`
3. **Launch & Learn**: `gtm-release-readiness` -> `metrics-experimentation` -> `stakeholder-alignment-comms`

## How to Use

1. Check [roles/manifest.json](./manifest.json) for skills marked `"status": "ready"`.
2. Install via Skills CLI (`npx skills add dungnv05/pm-toolkit`) or Claude Code Plugin Marketplace (`/plugin marketplace add dungnv05/pm-toolkit`), or copy `skills/<skill-name>/` manually (see [README.md](../README.md#installing-skills)).
3. Invoke skills by name or natural-language trigger, chaining outputs via each skill's `## Next Skills` handoffs.
