# Bridge Software Engineer (BrSE) Role Guide

**Pack ID:** `brse` (+ `core`)  
**Catalog Source:** [roles/manifest.json](./manifest.json)

## Role Scope

The **Bridge Software Engineer (BrSE)** bridges onshore clients and offshore engineering teams: eliminating specification ambiguity, running disciplined Hou-Ren-So communication with async timezone handoffs and bilingual meeting minutes, tracking Q&A clarifications, and aligning QA/UAT sign-offs across languages and time zones.

## Included Skills (8 Total: 4 Core + 4 BrSE)

### Core Shared Skills (`core`)
| Skill ID | Status | Focus |
|---|---|---|
| `stakeholder-discovery` | `planned` | Map client and offshore stakeholders and approval chains |
| `stakeholder-alignment-comms` | `planned` | Build Power x Interest maps, RACI alignment, escalations, and executive briefs |
| `decision-log-adr` | `planned` | Capture DACI/RAPID delivery decisions alongside lightweight ADRs |
| `acceptance-criteria` | `planned` | Convert client expectations into testable criteria |

### BrSE Pack Skills (`brse`)
| Skill ID | Status | Focus |
|---|---|---|
| `spec-gap-bridge` | `planned` | Detect ambiguities, implicit assumptions, and locale/business-rule gaps |
| `hou-ren-so-reporting` | `planned` | Structure Hou-Ren-So updates, risk escalations, async timezone handoffs, and bilingual meeting minutes |
| `qna-clarification-sheet` | `planned` | Maintain traceable Q&A sheets with proposed options and client sign-off |
| `offshore-qa-uat-bridge` | `planned` | Align offshore QA and client UAT on severity, evidence, and release gates |

## Recommended Workflow Chains

1. **Spec Intake & Clarification**: `spec-gap-bridge` -> `qna-clarification-sheet` -> `decision-log-adr` -> `acceptance-criteria`
2. **Daily / Weekly Client Cadence**: `hou-ren-so-reporting` -> `stakeholder-alignment-comms`
3. **Release & UAT Handover**: `acceptance-criteria` -> `offshore-qa-uat-bridge` -> `hou-ren-so-reporting`

## How to Use

1. Check [roles/manifest.json](./manifest.json) for skills marked `"status": "ready"`.
2. Install via Skills CLI (`npx skills add dungnv05/pm-toolkit`) or Claude Code Plugin Marketplace (`/plugin marketplace add dungnv05/pm-toolkit`), or copy `skills/<skill-name>/` manually (see [README.md](../README.md#installing-skills)).
3. Feed client specs, meeting notes, or defect lists into the relevant skill to produce structured, traceable artifacts.
