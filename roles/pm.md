# Product Manager (PM) Role Guide

**Pack ID:** `pm` (+ `core`)  
**Catalog Source:** [roles/manifest.json](./manifest.json)

## Role Scope

The **Product Manager (PM)** owns **what** to build and **why**: aligning customer opportunities with business outcomes, writing crisp requirements, prioritizing trade-offs, and validating impact through experimentation and launch readiness.

## Included Skills (10 Total: 4 Core + 6 PM)

### Core Shared Skills (`core`)
| Skill ID | Status | Focus |
|---|---|---|
| `stakeholder-discovery` | `planned` | Map stakeholders, incentives, and decision authority |
| `stakeholder-comms` | `planned` | Draft executive updates, alignment briefs, and escalations |
| `decision-log-adr` | `planned` | Record durable product decisions, options, and trade-offs |
| `acceptance-criteria` | `planned` | Write testable acceptance criteria and edge cases |

### PM Pack Skills (`pm`)
| Skill ID | Status | Focus |
|---|---|---|
| `product-strategy-okr` | `planned` | Translate vision into quarterly OKRs and north-star metrics |
| `opportunity-discovery` | `planned` | Synthesize user research into opportunity solution trees |
| `prd-authoring` | `planned` | Author lean, evidence-backed PRDs with clear non-goals |
| `prioritization-roadmap` | `planned` | Score and sequence initiatives (RICE/WSJF) into a roadmap |
| `metrics-experimentation` | `planned` | Design KPI trees, A/B hypotheses, and rollout guardrails |
| `gtm-release-readiness` | `planned` | Coordinate launch checklists, enablement, and post-launch checks |

## Recommended Workflow Chains

1. **Discovery to PRD**: `stakeholder-discovery` -> `opportunity-discovery` -> `prd-authoring` -> `acceptance-criteria`
2. **Quarterly Planning**: `product-strategy-okr` -> `prioritization-roadmap` -> `decision-log-adr` -> `stakeholder-comms`
3. **Launch & Learn**: `gtm-release-readiness` -> `metrics-experimentation` -> `stakeholder-comms`

## How to Use

1. Check [roles/manifest.json](./manifest.json) for skills marked `"status": "ready"`.
2. Copy the `core` and `pm` skill folders from `skills/<skill-name>/` into your agent runtime's skills directory (see [README.md](../README.md#installing-skills)).
3. Invoke skills by name or natural-language trigger, chaining outputs from one step as inputs to the next.
