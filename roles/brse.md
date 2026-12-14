# Bridge Software Engineer (BrSE) Role Guide

**Pack ID:** `brse` (+ `core`)  
**Catalog Source:** [roles/manifest.json](./manifest.json)

## Role Scope

The **Bridge Software Engineer (BrSE)** bridges onshore clients and offshore engineering teams: eliminating specification ambiguity, running disciplined Hou-Ren-So communication, tracking Q&A clarifications, and aligning QA/UAT sign-offs across languages and time zones.

## Included Skills (9 Total: 4 Core + 5 BrSE)

### Core Shared Skills (`core`)
| Skill ID | Status | Focus |
|---|---|---|
| `stakeholder-discovery` | `planned` | Map client and offshore stakeholders and approval chains |
| `stakeholder-comms` | `planned` | Draft clear, concise updates and escalations |
| `decision-log-adr` | `planned` | Capture agreed spec and architecture decisions |
| `acceptance-criteria` | `planned` | Convert client expectations into testable criteria |

### BrSE Pack Skills (`brse`)
| Skill ID | Status | Focus |
|---|---|---|
| `spec-gap-bridge` | `planned` | Detect ambiguities, implicit assumptions, and locale/business-rule gaps |
| `hou-ren-so-reporting` | `planned` | Structure Report-Contact-Consult (Hou-Ren-So) updates and escalations |
| `qna-clarification-sheet` | `planned` | Maintain traceable Q&A sheets with proposed options and client sign-off |
| `offshore-qa-uat-bridge` | `planned` | Align offshore QA and client UAT on severity, evidence, and release gates |
| `distributed-team-sync` | `planned` | Run async handoffs, bilingual minutes, and cross-timezone action tracking |

## Recommended Workflow Chains

1. **Spec Intake & Clarification**: `spec-gap-bridge` -> `qna-clarification-sheet` -> `decision-log-adr` -> `acceptance-criteria`
2. **Daily / Weekly Client Cadence**: `distributed-team-sync` -> `hou-ren-so-reporting` -> `stakeholder-comms`
3. **Release & UAT Handover**: `acceptance-criteria` -> `offshore-qa-uat-bridge` -> `hou-ren-so-reporting`

## How to Use

1. Check [roles/manifest.json](./manifest.json) for skills marked `"status": "ready"`.
2. Copy the `core` and `brse` skill folders from `skills/<skill-name>/` into your agent runtime's skills directory (see [README.md](../README.md#installing-skills)).
3. Feed client specs, meeting notes, or defect lists into the relevant skill to produce structured, traceable artifacts.
