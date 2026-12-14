# Project Manager (PjM) Role Guide

**Pack ID:** `pjm` (+ `core`)  
**Catalog Source:** [roles/manifest.json](./manifest.json)

## Role Scope

The **Project Manager (PjM)** owns **predictable delivery**: establishing charters and work breakdown structures, actively managing RAID logs, governing scope changes, reporting RAG project health, and driving continuous delivery improvements.

## Included Skills (9 Total: 4 Core + 5 PjM)

### Core Shared Skills (`core`)
| Skill ID | Status | Focus |
|---|---|---|
| `stakeholder-discovery` | `planned` | Map project sponsors, steering committees, and RACI owners |
| `stakeholder-comms` | `planned` | Draft sponsor updates, steering briefs, and escalations |
| `decision-log-adr` | `planned` | Log governance, scope, and baseline decisions |
| `acceptance-criteria` | `planned` | Define milestone exit criteria and deliverable sign-off |

### PjM Pack Skills (`pjm`)
| Skill ID | Status | Focus |
|---|---|---|
| `project-charter-wbs` | `planned` | Define project charter, milestones, WBS, and RACI matrix |
| `raid-risk-management` | `planned` | Track Risks, Assumptions, Issues, and Dependencies with mitigations |
| `change-request-control` | `planned` | Assess scope, schedule, and budget impact of change requests |
| `status-health-reporting` | `planned` | Produce weekly RAG health reports with blockers and asks |
| `delivery-governance-retro` | `planned` | Run stage-gate reviews and sprint/release retrospectives |

## Recommended Workflow Chains

1. **Project Kickoff**: `stakeholder-discovery` -> `project-charter-wbs` -> `raid-risk-management` -> `stakeholder-comms`
2. **Weekly Governance**: `raid-risk-management` -> `status-health-reporting` -> `decision-log-adr`
3. **Scope Change Control**: `change-request-control` -> `decision-log-adr` -> `status-health-reporting`
4. **Phase Closure**: `acceptance-criteria` -> `delivery-governance-retro` -> `stakeholder-comms`

## How to Use

1. Check [roles/manifest.json](./manifest.json) for skills marked `"status": "ready"`.
2. Copy the `core` and `pjm` skill folders from `skills/<skill-name>/` into your agent runtime's skills directory (see [README.md](../README.md#installing-skills)).
3. Run weekly status and RAID skills against your current sprint or milestone data to keep governance crisp.
