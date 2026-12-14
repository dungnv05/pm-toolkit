# Project Manager (PjM) Role Guide

**Pack ID:** `pjm` (+ `core`)  
**Catalog Source:** [roles/manifest.json](./manifest.json)

## Role Scope

The **Project Manager (PjM)** owns **predictable delivery**: establishing charters and work breakdown structures, forecasting sprint capacity and throughput, actively managing RAID logs, governing scope changes, reporting RAG/burnup steering health digests, and driving continuous delivery improvements.

## Included Skills (10 Total: 4 Core + 6 PjM)

### Core Shared Skills (`core`)
| Skill ID | Status | Focus |
|---|---|---|
| `stakeholder-discovery` | `planned` | Map project sponsors, steering committees, and RACI owners |
| `stakeholder-alignment-comms` | `planned` | Build Power x Interest maps, RACI alignment, difficult escalations, and sponsor briefs |
| `decision-log-adr` | `planned` | Log DACI/RAPID governance, scope, and baseline decisions alongside lightweight ADRs |
| `acceptance-criteria` | `planned` | Define milestone exit criteria and deliverable sign-off |

### PjM Pack Skills (`pjm`)
| Skill ID | Status | Focus |
|---|---|---|
| `project-charter-wbs` | `planned` | Define project charter, milestones, WBS, and RACI matrix |
| `sprint-capacity-forecasting` | `planned` | Forecast sprint capacity, velocity/throughput ranges, and commitment buffers |
| `raid-risk-management` | `planned` | Track Risks, Assumptions, Issues, and Dependencies with mitigations |
| `change-request-control` | `planned` | Assess scope, schedule, and budget impact of change requests |
| `status-health-reporting` | `planned` | Produce RAG status reports, milestone burnup summaries, and steering-committee health digests |
| `delivery-governance-retro` | `planned` | Run stage-gate reviews and sprint/release retrospectives |

## Recommended Workflow Chains

1. **Project Kickoff**: `stakeholder-discovery` -> `project-charter-wbs` -> `sprint-capacity-forecasting` -> `raid-risk-management`
2. **Weekly Governance**: `raid-risk-management` -> `status-health-reporting` -> `decision-log-adr`
3. **Scope Change Control**: `change-request-control` -> `decision-log-adr` -> `status-health-reporting`
4. **Phase Closure**: `acceptance-criteria` -> `delivery-governance-retro` -> `stakeholder-alignment-comms`

## How to Use

1. Check [roles/manifest.json](./manifest.json) for skills marked `"status": "ready"`.
2. Install via Skills CLI (`npx skills add dungnv05/pm-toolkit`) or Claude Code Plugin Marketplace (`/plugin marketplace add dungnv05/pm-toolkit`), or copy `skills/<skill-name>/` manually (see [README.md](../README.md#installing-skills)).
3. Run weekly status, capacity, and RAID skills against your current sprint or milestone data to keep governance crisp.
