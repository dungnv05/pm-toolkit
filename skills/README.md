# PM Toolkit Skills

This directory hosts reusable, role-based product, project, bridge, and technical program management skills following the open [agentskills.io](https://agentskills.io) flat-directory standard.

## Directory Convention

Every skill lives in its own flat folder directly under `skills/`:

```text
skills/
├── README.md
└── <skill-name>/
    ├── SKILL.md          # Required: frontmatter + core workflow
    ├── references/       # Optional: deep-dive checklists or domain guides
    └── scripts/          # Optional: deterministic helper scripts
```

- Folder names must be lowercase kebab-case (`a-z`, `0-9`, `-`), at most 64 characters, and match the `name` field in `SKILL.md` frontmatter.
- Every skill in `skills/<skill-name>/SKILL.md` must be registered in `roles/manifest.json` with `"status": "ready"`.
- Skills with `"status": "planned"` in `roles/manifest.json` are reserved for upcoming phases and do not have a `SKILL.md` on disk yet.

## Frontmatter Rules

Each `SKILL.md` must start with YAML frontmatter containing:

```yaml
---
name: example-skill-name
description: Concise, single-purpose summary of what the skill does and when to trigger it (<= 1024 chars, no XML tags).
license: MIT
metadata:
  pack: core # core | pm | brse | pjm | tpm
  roles:
    - pm
    - brse
  version: "1.0.0"
---
```

| Field | Rule |
|---|---|
| `name` | Matches `^[a-z0-9]+(?:-[a-z0-9]+)*$`, `<= 64` chars, identical to parent directory name |
| `description` | Non-empty, `<= 1024` chars, plain text only (no XML/HTML tags like `<tag>`) |
| `license` | Must be `MIT` |
| `metadata.pack` | One of `core`, `pm`, `brse`, `pjm`, `tpm` |
| `metadata.roles` | Non-empty list from `pm`, `brse`, `pjm`, `tpm` |
| `metadata.version` | Non-empty semantic version string (e.g. `"1.0.0"`) |

## Required Sections

Every `SKILL.md` body must include these seven H2 headings (see [templates/SKILL.template.md](../templates/SKILL.template.md)):

1. `## Purpose`
2. `## When to Use`
3. `## Inputs`
4. `## Step-by-Step Workflow`
5. `## Output Template`
6. `## Quality Checklist`
7. `## Anti-Patterns`

## Progressive Disclosure

Keep `SKILL.md` focused and scannable so agents load only what they need:

1. **Frontmatter (`name` + `description`)**: Always loaded by the host runtime for skill discovery and routing.
2. **Core `SKILL.md` body**: Loaded when the skill is triggered; contains the workflow, output template, checklist, and anti-patterns.
3. **Optional `references/` and `scripts/`**: Loaded on demand for complex templates, rubrics, or deterministic checks.

## Guardrails

- **100% English**: All skill instructions, templates, and examples must be written in English.
- **Public MIT hygiene**: Never include private company names, client data, personal emails, local user paths, API keys, tokens, or session credentials.
- **Validation**: Run the stdlib validator and unit tests before committing any change:

```bash
python scripts/validate_skills.py
python -m unittest discover -s scripts -p "test_*.py"
```
