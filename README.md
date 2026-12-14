# PM Toolkit — Multi-Agent Operating System & Role-Based AI Agent Skills

![Release](https://img.shields.io/badge/release-v2.0.0-blue)
![License](https://img.shields.io/badge/license-MIT-blue)
![Standard](https://img.shields.io/badge/standard-agentskills.io-purple)
![Skills](https://img.shields.io/badge/skills-29%20ready-brightgreen)
![Multi-Agent OS](https://img.shields.io/badge/Multi--Agent%20OS-8%20roles%20%7C%205%20lanes-indigo)
![Claude Code Plugin](https://img.shields.io/badge/Claude%20Code-Plugin%20Marketplace-black)

An open, MIT-licensed toolkit built around **two core pillars** for modern AI-assisted software delivery:

1. **Role-Based AI Agent Skills (29 MIT Skills):** Portable `agentskills.io` workflows for **Product Managers (PM)**, **Bridge SEs (BrSE)**, **Project Managers (PjM)**, and **Technical Program Managers (TPM)**, packaged for **OpenBot**, **Claude Code**, **Cursor**, **Codex**, and **Antigravity**.
2. **Multi-Agent Operating System (`multi-agent-ops/`):** A complete governance and execution framework (8 roles, 10 Core Rules, 5 delivery lanes, 90% Safe-Stop, 4 templates, and 8 role prompts) that coordinates specialized AI agents end-to-end.

---

## Pillar 1: Role-Based AI Agent Skills (29 MIT Skills)

Every skill lives in its own flat folder under `skills/<skill-name>/SKILL.md` (`<= 250` lines, trigger-first description, 8 structured sections including `## Next Skills` handoffs) and is registered in [roles/manifest.json](./roles/manifest.json) and [.claude-plugin/marketplace.json](./.claude-plugin/marketplace.json).

### Quick Start

All **29/29 skills** are `"status": "ready"` in [roles/manifest.json](./roles/manifest.json). Install via the Skills CLI, the Claude Code Plugin Marketplace, or direct copy into your agent runtime:

```bash
# Skills CLI (agentskills.io — Antigravity, Claude Code, Cursor, Codex)
# Target specific agent(s) with -a (omitting -a selects all auto-detected agents by default):
npx skills add dungnv05/pm-toolkit -a claude-code
npx skills add dungnv05/pm-toolkit -a cursor
npx skills add dungnv05/pm-toolkit -a antigravity

# Install a single skill into a specific agent:
npx skills add dungnv05/pm-toolkit -a cursor --skill prd-authoring
```

> **OpenBot note:** The `skills` CLI has no `openbot` target yet. Copy `skills/<skill-name>/` into `<agent-workspace>/.agents/skills/`, or run `npx skills add dungnv05/pm-toolkit -a antigravity` inside the agent workspace.

```text
# Claude Code Plugin Marketplace
/plugin marketplace add dungnv05/pm-toolkit
```

### Runtime Directory Mapping

Or copy `skills/<skill-name>/` directly into your runtime's skills directory:

| Runtime | Target Skills Directory |
|---|---|
| **OpenBot** | `<agent-workspace>/.agents/skills/<skill-name>/` (manual copy, or `npx skills add dungnv05/pm-toolkit -a antigravity` inside the agent workspace) |
| **Claude Code** | `.claude/skills/<skill-name>/` (project) or `~/.claude/skills/<skill-name>/` (global), or `/plugin marketplace add dungnv05/pm-toolkit` |
| **Cursor** | `.cursor/skills/<skill-name>/` |
| **Codex** | `.codex/skills/<skill-name>/` (project) or `~/.codex/skills/<skill-name>/` (global) |
| **Antigravity** | `.agents/skills/<skill-name>/` (or `npx skills add dungnv05/pm-toolkit -a antigravity`) |

### 29-Skill Catalog

| Pack | Role Guide | Skills |
|---|---|---|
| **Core (4)** | Shared across all roles ([skills/README.md](./skills/README.md)) | `stakeholder-discovery`, `stakeholder-alignment-comms`, `decision-log-adr`, `acceptance-criteria` |
| **PM (9)** | [roles/pm.md](./roles/pm.md) | `product-strategy-okr`, `opportunity-discovery`, `competitive-battlecard`, `prd-authoring`, `user-story-slicing`, `prioritization-roadmap`, `pricing-packaging-monetization`, `metrics-experimentation`, `gtm-release-readiness` |
| **BrSE (4)** | [roles/brse.md](./roles/brse.md) | `spec-gap-bridge`, `hou-ren-so-reporting`, `qna-clarification-sheet`, `offshore-qa-uat-bridge` |
| **PjM (6)** | [roles/pjm.md](./roles/pjm.md) | `project-charter-wbs`, `sprint-capacity-forecasting`, `raid-risk-management`, `change-request-control`, `status-health-reporting`, `delivery-governance-retro` |
| **TPM (6)** | [roles/tpm.md](./roles/tpm.md) | `rfc-technical-scoping`, `cross-team-dependency-map`, `execution-drift-audit`, `migration-cutover-runbook`, `incident-postmortem-coe`, `eng-program-metrics` |

### Example Workflow Chains

Skills compose cleanly into end-to-end delivery chains via each skill's `## Next Skills` section:

- **PM (Discovery to Delivery):** `stakeholder-discovery` -> `opportunity-discovery` -> `prd-authoring` -> `user-story-slicing` -> `acceptance-criteria`
- **BrSE (Spec Intake to UAT):** `spec-gap-bridge` -> `qna-clarification-sheet` -> `offshore-qa-uat-bridge` -> `hou-ren-so-reporting`
- **PjM (Kickoff to Governance):** `project-charter-wbs` -> `sprint-capacity-forecasting` -> `raid-risk-management` -> `status-health-reporting` -> `delivery-governance-retro`
- **TPM (RFC to Cutover):** `rfc-technical-scoping` -> `cross-team-dependency-map` -> `migration-cutover-runbook` -> `incident-postmortem-coe`

---

## Pillar 2: Multi-Agent Operating System (`multi-agent-ops/`)

[multi-agent-ops/](./multi-agent-ops/README.md) is a modular Multi-Agent Operating System Starter Setup Kit (v2) for orchestrating specialized AI agents with clear boundaries, independent review gates, and predictable handoffs.

### What's Included

| Component | Purpose | Entry Point |
|---|---|---|
| **Team Roster & Governance** | 10 Core Rules, 8 defined agent roles (Orchestrator, BA, Technical Architect, Senior Engineer, QA, Security, Product Designer, PM Bot), and ownership boundaries | [multi-agent-ops/ROSTER.md](./multi-agent-ops/ROSTER.md) |
| **Delivery Workflow & Lanes** | 5 execution lanes (`micro-fix`, `code-lite`, `code-full`, `design-only`, `ops-research`), commit-SHA gate verification, direct technical fix loops, and the 90% Safe-Stop rule | [multi-agent-ops/WORKFLOW.md](./multi-agent-ops/WORKFLOW.md) |
| **4 Operational Templates** | Ready-to-use `TASK_BRIEF`, `AGENT_OUTPUT_CONTRACT`, `RESUME`, and `GATE_LOG` templates | [multi-agent-ops/templates/](./multi-agent-ops/templates/) |
| **8 Role Prompts** | Copy-paste system prompts for every role in the roster | [multi-agent-ops/prompts/](./multi-agent-ops/prompts/) |
| **Model Tiering Guide** | Example model-to-role routing for balancing cost, speed, and reasoning depth | [multi-agent-ops/model-tiers.example.md](./multi-agent-ops/model-tiers.example.md) |

### How the 29 Skills Plug Into the Multi-Agent OS

The two pillars are designed to run together:

- **Assign role packs to roster agents:** Equip your BA/PM agent with `Core + PM`, your Bridge SE agent with `Core + BrSE`, your PM Bot / delivery coordinator with `Core + PjM`, and your Technical Architect / TPM agent with `Core + TPM`.
- **Attach skills to `TASK_BRIEF`:** Reference specific `skills/<skill-name>/SKILL.md` workflows in the `SKILLS:` field of a task brief so agents produce standardized artifacts (PRDs, RFCs, RAID logs, acceptance criteria, cutover runbooks) before hitting TA, Security, and QA gates.
- **Chain across lanes:** Use each skill's `## Next Skills` handoff to move work cleanly from discovery and scoping into implementation and release governance.

### On-Demand Skill Loading

Each enabled skill adds a small fixed token cost (~40-60 tokens) to every turn. To keep context lean, enable only always-used skills and list occasional or project-specific skills in a lightweight index using [multi-agent-ops/templates/skills-index.md](./multi-agent-ops/templates/skills-index.md). On-demand skills have zero idle cost and require only a small index read plus the target `SKILL.md` when a task needs them; agents never toggle skills themselves, and any skill needed in 3+ tasks is escalated to the Orchestrator to enable permanently.

---

## Who This Is For

- **Product Managers (PM):** Standardize discovery, PRDs, story slicing, prioritization, pricing, experimentation, and GTM readiness across AI coding and writing agents.
- **Bridge SEs (BrSE):** Bridge client and offshore engineering teams with structured spec-gap audits, Q&A clarification sheets, UAT triage, and Hou-Ren-So reporting.
- **Project Managers (PjM):** Run predictable delivery with charters/WBS, sprint capacity forecasting, RAID logs, change request control, and executive health updates.
- **Technical Program Managers (TPM):** Drive cross-team RFC scoping, dependency maps, execution drift audits, migration cutover runbooks, COE postmortems, and engineering program metrics.
- **AI Agent Builders & Multi-Agent Teams:** Combine validated `agentskills.io` workflows with a turnkey Multi-Agent Operating System in OpenBot, Claude Code, Cursor, Codex, or Antigravity.

---

## Repo Structure & Validation / CI

```text
pm-toolkit/
├── skills/                         # Pillar 1: 29 flat MIT skills (skills/<name>/SKILL.md) + skills/README.md
├── roles/                          # Pillar 1: Role pack guides (pm.md, brse.md, pjm.md, tpm.md) + manifest.json
├── .claude-plugin/marketplace.json # Pillar 1: Claude Code Plugin Marketplace manifest
├── templates/SKILL.template.md     # Pillar 1: Standard 8-section skill authoring template
├── multi-agent-ops/                # Pillar 2: Multi-Agent OS (ROSTER, WORKFLOW, 4 templates, 8 role prompts)
├── scripts/
│   ├── validate_skills.py          # Python 3 stdlib validator (frontmatter, manifest, marketplace, hygiene)
│   └── test_validate_skills.py     # 15/15 stdlib unit tests covering validator & marketplace rules
├── .github/workflows/
│   └── validate-skills.yml         # GitHub Actions CI running validator + unit tests on push/PR
└── CHANGELOG.md                    # Release history
```

Run the zero-dependency Python 3 validator and unit test suite locally (also enforced in GitHub Actions via [.github/workflows/validate-skills.yml](./.github/workflows/validate-skills.yml)):

```bash
python scripts/validate_skills.py
python -m unittest discover -s scripts -p "test_*.py"
```

See [CHANGELOG.md](./CHANGELOG.md) for full release notes.

---

## Feedback & Issues

Found a bug, want a new skill, or have a workflow suggestion? Open an issue at:
https://github.com/dungnv05/pm-toolkit/issues

## License

MIT — free to use, adapt, and redistribute.
