# PM + QA Automation Toolkit

![GitHub release](https://img.shields.io/github/v/release/dungnv05/pm-toolkit)  
![License](https://img.shields.io/badge/license-MIT-blue)  
![Notion](https://img.shields.io/badge/Notion-Template-black)  
![Robot Framework](https://img.shields.io/badge/Robot%20Framework-6%2B-green)  

All-in-one starter kit for **product managers who also run QA**: a sellable Notion workspace scaffold, ready-to-run Robot Framework + Playwright test examples, and LLM prompt templates for acceptance criteria.

---

## What You Get

| Path | Purpose |
|---|---|
| `notion-template/` | Docs + schema to build the PM + QA Notion workspace |
| `robot-playwright/` | Hybrid automation starter using Robot Framework + Playwright |
| `acceptance-prompts/` | Copy-paste prompts for Notion AI / ChatGPT to generate acceptance criteria |
| `multi-agent-ops/` | Modular Multi-Agent Operating System Starter Setup Kit (v2): roster, workflow, templates, and 8 role prompts |
| `skills/` & `roles/` | Role-based AI skill architecture (`agentskills.io` + `.claude-plugin/marketplace.json`): 4 role guides, 29-skill manifest, template, and stdlib validator |

---

## Who This Is For

- **PMs wearing a QA hat** who want one place for stories, tests, and bugs
- **QA leads** tracking manual + automation coverage in one workspace
- **Indie hackers / micro-sellers** building and selling Notion templates

---

## Quick Start

### 1) Notion Template Setup
1. Open `notion-template/SETUP.md`.
2. Create the databases: **Sprint Stories**, **Test Cases**, and **Bugs**.
3. Follow `notion-template/schema.md` to add properties and relations.
4. Use the sample data in this README to validate your setup.

### 2) Run Automation Starter
```bash
git clone https://github.com/dungnv05/pm-toolkit.git
cd pm-toolkit/robot-playwright
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
playwright install chromium
robot src/
```

### 3) Use Acceptance Criteria Prompts
1. Open `acceptance-prompts/acceptance-criteria-prompts.md`.
2. Copy a prompt into Notion AI or any LLM.
3. Replace bracketed placeholders with your story details.

### 4) Multi-Agent Operating System Starter Kit
1. Open [multi-agent-ops/README.md](./multi-agent-ops/README.md) and replace the 10 configuration placeholders.
2. Copy [multi-agent-ops/model-tiers.example.md](./multi-agent-ops/model-tiers.example.md) to `model-tiers.md` with your runtime model IDs.
3. Load [multi-agent-ops/ROSTER.md](./multi-agent-ops/ROSTER.md) and the 8 starter prompts in `multi-agent-ops/prompts/` into your agent platform.

---

## Notion Workspace at a Glance

### Databases

#### 1) Sprint Stories
User stories with acceptance criteria, sprint, module, status, and priority.

Suggested views:
- **Board** grouped by Status
- **Table** sorted by Priority + Sprint
- **Gallery** grouped by Module

#### 2) Test Cases
Test repository linked to stories. Tracks type, automation status, priority, severity, steps, and owner.

Suggested views:
- **Board** grouped by Status
- **Table** filtered by Automation = true for coverage view
- **Gallery** grouped by Module + Type

#### 3) Bugs
Bug tracker linked to test cases and stories with severity, priority, status, environment, due date, and reporter.

Suggested views:
- **Board** grouped by Status
- **Table** filtered by Severity = Blocker / Critical
- **Calendar** by Due Date

### Relations
- `Sprint Stories` `Linked TC` → `Test Cases`
- `Test Cases` `Linked Story` → `Sprint Stories`
- `Bugs` `Linked Story` → `Sprint Stories`
- `Bugs` `Linked TC` → `Test Cases`

### Sample Notion Template
https://nickel-cloak-317.notion.site/PM-QA-Workspace-39a57f7f53fe8106af32f98aa3bafb37?source=copy_link
---

## Robot Framework + Playwright Starter

See `robot-playwright/README.md` for install, setup, and how to add tests.

Example test: `robot-playwright/src/login.robot`

---

## Acceptance Criteria Prompt Pack

See `acceptance-prompts/README.md` for prompt templates and how to use them with an LLM.

---

## Multi-Agent Ops Starter Kit

See [multi-agent-ops/README.md](./multi-agent-ops/README.md) for the full v2 Multi-Agent Operating System Starter Setup Kit:

- **Playbook & Guardrails:** [multi-agent-ops/ROSTER.md](./multi-agent-ops/ROSTER.md) (10 Core Rules, 8 roles, strict ownership, security/secret hygiene) and [multi-agent-ops/WORKFLOW.md](./multi-agent-ops/WORKFLOW.md) (Mermaid workflow, 5 modifiers, retry & 90% Safe-Stop).
- **Templates (4):** `task-brief.md`, `report.md`, `compact-verdict.md`, and `decision-packet.md` under `multi-agent-ops/templates/`.
- **Starter Role Prompts (8):** Ready-to-use prompts for Orchestrator, Engineer, Technical Architect, Security, QA, BA, Product Designer, and PM / Tracker under `multi-agent-ops/prompts/`.

---

## Role-Based AI Skills (`agentskills.io` Standard)

This repository includes a flat, portable skill architecture under `skills/<name>/SKILL.md` backed by [roles/manifest.json](./roles/manifest.json), [.claude-plugin/marketplace.json](./.claude-plugin/marketplace.json), [skills/README.md](./skills/README.md), and [templates/SKILL.template.md](./templates/SKILL.template.md).

### 4 Role Packs + Core Shared Pack (29 Skills)

| Pack | Guide | Skills |
|---|---|---|
| **Core (4)** | Shared across all roles | `stakeholder-discovery`, `stakeholder-alignment-comms`, `decision-log-adr`, `acceptance-criteria` |
| **PM (9)** | [roles/pm.md](./roles/pm.md) | `product-strategy-okr`, `opportunity-discovery`, `competitive-battlecard`, `prd-authoring`, `user-story-slicing`, `prioritization-roadmap`, `pricing-packaging-monetization`, `metrics-experimentation`, `gtm-release-readiness` |
| **BrSE (4)** | [roles/brse.md](./roles/brse.md) | `spec-gap-bridge`, `hou-ren-so-reporting`, `qna-clarification-sheet`, `offshore-qa-uat-bridge` |
| **PjM (6)** | [roles/pjm.md](./roles/pjm.md) | `project-charter-wbs`, `sprint-capacity-forecasting`, `raid-risk-management`, `change-request-control`, `status-health-reporting`, `delivery-governance-retro` |
| **TPM (6)** | [roles/tpm.md](./roles/tpm.md) | `rfc-technical-scoping`, `cross-team-dependency-map`, `execution-drift-audit`, `migration-cutover-runbook`, `incident-postmortem-coe`, `eng-program-metrics` |

> **Status (29/29 ready — v2.0.0):** All 5 packs are `"status": "ready"` in `roles/manifest.json` — **Core Shared Pack (4)**, **PM Pack (9)**, **BrSE Pack (4)**, **PjM Pack (6)**, and **TPM Pack (6)**.

### Example Workflow Chains

- **PM (Discovery to Delivery):** `stakeholder-discovery` -> `opportunity-discovery` -> `prd-authoring` -> `user-story-slicing` -> `acceptance-criteria`
- **BrSE (Spec Intake to UAT):** `spec-gap-bridge` -> `qna-clarification-sheet` -> `offshore-qa-uat-bridge` -> `hou-ren-so-reporting`
- **PjM (Kickoff to Governance):** `project-charter-wbs` -> `sprint-capacity-forecasting` -> `raid-risk-management` -> `status-health-reporting` -> `delivery-governance-retro`
- **TPM (RFC to Cutover):** `rfc-technical-scoping` -> `cross-team-dependency-map` -> `migration-cutover-runbook` -> `incident-postmortem-coe`

### Installing Skills (v2.0.0 Quick Start)

All 29 skills are `"status": "ready"` in `roles/manifest.json`. Install via CLI, Claude Code Plugin Marketplace, or direct copy into your agent runtime:

```bash
# Skills CLI (agentskills.io — Antigravity, Cursor, Codex, OpenBot)
npx skills add dungnv05/pm-toolkit
```

```text
# Claude Code Plugin Marketplace
/plugin marketplace add dungnv05/pm-toolkit
```

Or copy `skills/<skill-name>/` directly into your runtime's skills directory:

| Runtime | Target Skills Directory |
|---|---|
| **OpenBot** | `<agent-workspace>/.agents/skills/<skill-name>/` |
| **Claude Code** | `.claude/skills/<skill-name>/` (project) or `~/.claude/skills/<skill-name>/` (global), or `/plugin marketplace add dungnv05/pm-toolkit` |
| **Cursor** | `.cursor/skills/<skill-name>/` |
| **Codex** | `.codex/skills/<skill-name>/` (project) or `~/.codex/skills/<skill-name>/` (global) |
| **Antigravity** | `.agents/skills/<skill-name>/` (or `npx skills add dungnv05/pm-toolkit`) |

### Validating Skills & Hygiene

Run the Python 3 standard-library validator and unit tests locally:

```bash
python scripts/validate_skills.py
python -m unittest discover -s scripts -p "test_*.py"
```

---

## Selling This Template

1. Build the Notion workspace using this repo and SETUP.md.
2. Publish the template or create a landing page with your price and delivery instructions.
3. Sell via Gumroad, LemonSqueezy, or Notion Template Gallery.
4. Bundle this GitHub repo as a buyer bonus.

## Feedback & Issues

Open an issue at:  
https://github.com/dungnv05/pm-toolkit/issues

## License

MIT - feel free to reuse and modify.
