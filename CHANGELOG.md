# Changelog

All notable changes to `dungnv05/pm-toolkit` are documented in this file.

## [Unreleased]

### Removed
- Removed the legacy `notion-template/` module (`SETUP.md`, `schema.md`, `template-link.md`) and all Notion workspace references from `README.md`.
- Removed legacy QA & Prompt Extras modules (`robot-playwright/` and `acceptance-prompts/`) so the repository is strictly focused on **Role-Based AI Agent Skills** and the **Multi-Agent Operating System** (`multi-agent-ops/`).

### Changed
- Refocused `README.md` strictly around two core pillars: **Role-Based AI Agent Skills** (29 MIT `agentskills.io` workflows across Core, PM, BrSE, PjM, and TPM) and the **Multi-Agent Operating System** (`multi-agent-ops/`), removing the legacy **QA & Prompt Extras** section.

## [2.0.0] - 2026-12-14

### Added
- **29 MIT-Licensed English Agent Skills across 5 Role Packs** (`agentskills.io` flat layout under `skills/<name>/SKILL.md`, each `<= 250` lines with trigger-first descriptions, negative triggers, 8 standardized sections including `## Next Skills`, and inline redaction hygiene):
  - **Core Shared Pack (4)**: `stakeholder-discovery`, `stakeholder-alignment-comms`, `decision-log-adr`, `acceptance-criteria`.
  - **Product Manager Pack (9)**: `product-strategy-okr`, `opportunity-discovery`, `competitive-battlecard`, `prd-authoring`, `user-story-slicing`, `prioritization-roadmap`, `pricing-packaging-monetization`, `metrics-experimentation`, `gtm-release-readiness`.
  - **Bridge Software Engineer Pack (4)**: `spec-gap-bridge`, `hou-ren-so-reporting`, `qna-clarification-sheet`, `offshore-qa-uat-bridge`.
  - **Project Manager Pack (6)**: `project-charter-wbs`, `sprint-capacity-forecasting`, `raid-risk-management`, `change-request-control`, `status-health-reporting`, `delivery-governance-retro`.
  - **Technical Program Manager Pack (6)**: `rfc-technical-scoping`, `cross-team-dependency-map`, `execution-drift-audit`, `migration-cutover-runbook`, `incident-postmortem-coe`, `eng-program-metrics`.
- **Role Guides & Catalog**: `roles/manifest.json` (29/29 ready) plus dedicated role guides (`roles/pm.md`, `roles/brse.md`, `roles/pjm.md`, `roles/tpm.md`) and `templates/SKILL.template.md`.
- **Cross-Platform Packaging**: `.claude-plugin/marketplace.json` for Claude Code Plugin Marketplace (`/plugin marketplace add dungnv05/pm-toolkit`) alongside Skills CLI (`npx skills add dungnv05/pm-toolkit`) and manual runtime install instructions for OpenBot, Claude Code, Cursor, Codex, and Antigravity.
- **Stdlib Validator, Unit Tests & CI**: `scripts/validate_skills.py` (Python 3 stdlib only) and `scripts/test_validate_skills.py` wired into `.github/workflows/validate-skills.yml`, validating manifest integrity, marketplace plugin schemas (including duplicate skill IDs and safe local `source` paths), skill frontmatter/sections/line budgets, disk sync, and public-repo hygiene.

### Preserved
- **Companion Modules**: Kept `notion-template/`, `robot-playwright/`, `acceptance-prompts/`, and `multi-agent-ops/` intact and backward-compatible.
