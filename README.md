# PM Toolkit — AI Agent Skills Kit for PM, BrSE, PjM & TPM

![Release](https://img.shields.io/badge/release-v2.0.0-blue)
![License](https://img.shields.io/badge/license-MIT-blue)
![Standard](https://img.shields.io/badge/standard-agentskills.io-purple)
![Skills](https://img.shields.io/badge/skills-29%20ready-brightgreen)
![Claude Code Plugin](https://img.shields.io/badge/Claude%20Code-Plugin%20Marketplace-black)

An open, MIT-licensed **AI Agent Skills Kit** containing **29 production-ready English skills** for **Product Managers (PM)**, **Bridge SEs (BrSE)**, **Project Managers (PjM)**, and **Technical Program Managers (TPM)**. Built on the flat [agentskills.io](https://agentskills.io) standard and packaged for **OpenBot**, **Claude Code**, **Cursor**, **Codex**, and **Antigravity**.

---

## Quick Start

All **29/29 skills** are `"status": "ready"` in [roles/manifest.json](./roles/manifest.json). Install via the Skills CLI, the Claude Code Plugin Marketplace, or direct copy into your agent runtime:

```bash
# Skills CLI (agentskills.io — Antigravity, Cursor, Codex, OpenBot)
npx skills add dungnv05/pm-toolkit
```

```text
# Claude Code Plugin Marketplace
/plugin marketplace add dungnv05/pm-toolkit
```

### Runtime Directory Mapping

Or copy `skills/<skill-name>/` directly into your runtime's skills directory:

| Runtime | Target Skills Directory |
|---|---|
| **OpenBot** | `<agent-workspace>/.agents/skills/<skill-name>/` |
| **Claude Code** | `.claude/skills/<skill-name>/` (project) or `~/.claude/skills/<skill-name>/` (global), or `/plugin marketplace add dungnv05/pm-toolkit` |
| **Cursor** | `.cursor/skills/<skill-name>/` |
| **Codex** | `.codex/skills/<skill-name>/` (project) or `~/.codex/skills/<skill-name>/` (global) |
| **Antigravity** | `.agents/skills/<skill-name>/` (or `npx skills add dungnv05/pm-toolkit`) |

---

## 29-Skill Catalog

Every skill lives in its own flat folder under `skills/<skill-name>/SKILL.md` (`<= 250` lines, trigger-first description, 8 structured sections including `## Next Skills` handoffs) and is registered in [roles/manifest.json](./roles/manifest.json) and [.claude-plugin/marketplace.json](./.claude-plugin/marketplace.json).

| Pack | Role Guide | Skills |
|---|---|---|
| **Core (4)** | Shared across all roles ([skills/README.md](./skills/README.md)) | `stakeholder-discovery`, `stakeholder-alignment-comms`, `decision-log-adr`, `acceptance-criteria` |
| **PM (9)** | [roles/pm.md](./roles/pm.md) | `product-strategy-okr`, `opportunity-discovery`, `competitive-battlecard`, `prd-authoring`, `user-story-slicing`, `prioritization-roadmap`, `pricing-packaging-monetization`, `metrics-experimentation`, `gtm-release-readiness` |
| **BrSE (4)** | [roles/brse.md](./roles/brse.md) | `spec-gap-bridge`, `hou-ren-so-reporting`, `qna-clarification-sheet`, `offshore-qa-uat-bridge` |
| **PjM (6)** | [roles/pjm.md](./roles/pjm.md) | `project-charter-wbs`, `sprint-capacity-forecasting`, `raid-risk-management`, `change-request-control`, `status-health-reporting`, `delivery-governance-retro` |
| **TPM (6)** | [roles/tpm.md](./roles/tpm.md) | `rfc-technical-scoping`, `cross-team-dependency-map`, `execution-drift-audit`, `migration-cutover-runbook`, `incident-postmortem-coe`, `eng-program-metrics` |

---

## Example Workflow Chains

Skills compose cleanly into end-to-end delivery chains via each skill's `## Next Skills` section:

- **PM (Discovery to Delivery):** `stakeholder-discovery` -> `opportunity-discovery` -> `prd-authoring` -> `user-story-slicing` -> `acceptance-criteria`
- **BrSE (Spec Intake to UAT):** `spec-gap-bridge` -> `qna-clarification-sheet` -> `offshore-qa-uat-bridge` -> `hou-ren-so-reporting`
- **PjM (Kickoff to Governance):** `project-charter-wbs` -> `sprint-capacity-forecasting` -> `raid-risk-management` -> `status-health-reporting` -> `delivery-governance-retro`
- **TPM (RFC to Cutover):** `rfc-technical-scoping` -> `cross-team-dependency-map` -> `migration-cutover-runbook` -> `incident-postmortem-coe`

---

## Who This Is For

- **Product Managers (PM):** Standardize discovery, PRDs, story slicing, prioritization, pricing, experimentation, and GTM readiness across AI coding and writing agents.
- **Bridge SEs (BrSE):** Bridge client and offshore engineering teams with structured spec-gap audits, Q&A clarification sheets, UAT triage, and Hou-Ren-So reporting.
- **Project Managers (PjM):** Run predictable delivery with charters/WBS, sprint capacity forecasting, RAID logs, change request control, and executive health updates.
- **Technical Program Managers (TPM):** Drive cross-team RFC scoping, dependency maps, execution drift audits, migration cutover runbooks, COE postmortems, and engineering program metrics.
- **AI Agent Builders & Multi-Agent Teams:** Drop portable, validated `agentskills.io` workflows directly into OpenBot, Claude Code, Cursor, Codex, or Antigravity.

---

## Repo Structure & Validation / CI

```text
pm-toolkit/
├── skills/                         # 29 flat MIT skills (skills/<name>/SKILL.md) + skills/README.md
├── roles/                          # Role pack guides (pm.md, brse.md, pjm.md, tpm.md) + manifest.json
├── .claude-plugin/marketplace.json # Claude Code Plugin Marketplace manifest
├── templates/SKILL.template.md     # Standard 8-section skill authoring template
├── scripts/
│   ├── validate_skills.py          # Python 3 stdlib validator (frontmatter, manifest, marketplace, hygiene)
│   └── test_validate_skills.py     # 15/15 stdlib unit tests covering validator & marketplace rules
├── .github/workflows/
│   └── validate-skills.yml         # GitHub Actions CI running validator + unit tests on push/PR
├── CHANGELOG.md                    # Release history (v2.0.0)
├── multi-agent-ops/                # Companion: Multi-Agent Ops Starter Kit (v2)
├── notion-template/                # Companion: PM + QA Notion workspace schema & setup
├── robot-playwright/               # Companion: Robot Framework + Playwright automation starter
└── acceptance-prompts/             # Companion: LLM prompts for acceptance criteria
```

Run the zero-dependency Python 3 validator and unit test suite locally (also enforced in GitHub Actions via [.github/workflows/validate-skills.yml](./.github/workflows/validate-skills.yml)):

```bash
python scripts/validate_skills.py
python -m unittest discover -s scripts -p "test_*.py"
```

---

## Companion Modules

Alongside the v2.0.0 AI Agent Skills Kit, this repository retains four standalone companion modules:

| Module | Purpose | Entry Point |
|---|---|---|
| `multi-agent-ops/` | Modular Multi-Agent Operating System Starter Setup Kit (v2): roster, workflow, 4 templates, and 8 role prompts | [multi-agent-ops/README.md](./multi-agent-ops/README.md) |
| `notion-template/` | Schema and setup guide for a PM + QA Notion workspace (Sprint Stories, Test Cases, Bugs) | [notion-template/SETUP.md](./notion-template/SETUP.md) |
| `robot-playwright/` | Hybrid browser automation starter using Robot Framework + Playwright | [robot-playwright/README.md](./robot-playwright/README.md) |
| `acceptance-prompts/` | Copy-paste LLM prompts for generating structured acceptance criteria | [acceptance-prompts/README.md](./acceptance-prompts/README.md) |

See [CHANGELOG.md](./CHANGELOG.md) for full release notes.

---

## Feedback & Issues

Found a bug, want a new skill, or have a workflow suggestion? Open an issue at:
https://github.com/dungnv05/pm-toolkit/issues

## License

MIT — free to use, adapt, and redistribute.