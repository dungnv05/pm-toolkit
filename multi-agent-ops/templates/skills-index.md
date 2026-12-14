# SKILLS_INDEX - On-Demand Skill Catalog

Read this file **only** when a task needs a skill that is not enabled by default. Never enable or disable skills yourself.

## How to Use

1. Find the matching skill in the table below.
2. Open and follow its `SKILL.md` for the current task only.
3. No cleanup is needed when the task ends.
4. If the same indexed skill is needed in 3+ tasks, ask Orchestrator to enable it permanently.

## Enable vs. Index Guidance

- **Keep enabled:** Core, always-used skills that an agent needs on most turns (small fixed prompt cost every turn).
- **Keep in this index:** Occasional, specialized, or project-specific skills (zero idle token cost; read this index and the target `SKILL.md` only when a task calls for it).

## Indexed Skills (Example Rows)

Replace or extend the example rows below with your team's occasional skills:

| Skill | Use when | Where to load |
|---|---|---|
| `prd-authoring` *(example)* | Authoring a lean, evidence-backed Product Requirements Document (PRD) | `skills/prd-authoring/SKILL.md` |
| `rfc-technical-scoping` *(example)* | Scoping a cross-team technical RFC, API/data contract, or architecture review | `skills/rfc-technical-scoping/SKILL.md` |
| `migration-cutover-runbook` *(example)* | Planning a zero-downtime migration, backfill, or cutover runbook | `skills/migration-cutover-runbook/SKILL.md` |
