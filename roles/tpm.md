# Technical Program Manager (TPM) Role Guide

**Pack ID:** `tpm` (+ `core`)  
**Catalog Source:** [roles/manifest.json](./manifest.json)

## Role Scope

The **Technical Program Manager (TPM)** orchestrates **complex, cross-team technical execution**: scoping architectural RFCs, mapping critical-path dependencies, auditing execution drift, running zero-downtime migrations, leading blameless postmortems, and tracking engineering program metrics.

## Included Skills (10 Total: 4 Core + 6 TPM)

### Core Shared Skills (`core`)
| Skill ID | Status | Focus |
|---|---|---|
| `stakeholder-discovery` | `planned` | Map engineering leads, platform owners, and executive sponsors |
| `stakeholder-alignment-comms` | `planned` | Align engineering and executive stakeholders on technical trade-offs and escalations |
| `decision-log-adr` | `planned` | Record DACI/RAPID program decisions alongside lightweight architectural ADRs |
| `acceptance-criteria` | `planned` | Define non-functional and operational readiness criteria |

### TPM Pack Skills (`tpm`)
| Skill ID | Status | Focus |
|---|---|---|
| `rfc-technical-scoping` | `planned` | Structure technical RFCs, NFRs, and system trade-offs |
| `cross-team-dependency-map` | `planned` | Map critical-path dependencies, API contracts, and handoffs |
| `execution-drift-audit` | `planned` | Detect schedule/scope/tech-debt drift early and plan recovery |
| `migration-cutover-runbook` | `planned` | Build dry-run checklists, rollback triggers, and go/no-go gates |
| `incident-postmortem-coe` | `planned` | Lead blameless 5-Whys postmortems and COE preventive actions |
| `eng-program-metrics` | `planned` | Track DORA, reliability SLOs, predictability, and cycle time |

## Recommended Workflow Chains

1. **Architecture & Alignment**: `rfc-technical-scoping` -> `cross-team-dependency-map` -> `decision-log-adr`
2. **Program Execution**: `cross-team-dependency-map` -> `execution-drift-audit` -> `eng-program-metrics` -> `stakeholder-alignment-comms`
3. **Production Cutover & Reliability**: `migration-cutover-runbook` -> `acceptance-criteria` -> `incident-postmortem-coe`

## How to Use

1. Check [roles/manifest.json](./manifest.json) for skills marked `"status": "ready"`.
2. Install via Skills CLI (`npx skills add dungnv05/pm-toolkit`) or Claude Code Plugin Marketplace (`/plugin marketplace add dungnv05/pm-toolkit`), or copy `skills/<skill-name>/` manually (see [README.md](../README.md#installing-skills)).
3. Pair TPM skills with [multi-agent-ops/ROSTER.md](../multi-agent-ops/ROSTER.md) for multi-agent technical delivery.
