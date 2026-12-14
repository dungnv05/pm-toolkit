# TASK_BRIEF Template (16 Fields, `<= 50 Lines`)

Keep every `TASK_BRIEF` under 50 lines. Use at most 5 behavioral acceptance criteria (`AC1..AC5`), each tagged `(machine)` or `(judgment)`. Executors never edit `ACCEPTANCE`.

```yaml
JOB: code | research | spec | design | qa | ops
TASK_ID: T-YYYYMMDD-01
GOAL: One clear sentence describing the desired outcome.
NON_GOALS:
  - Explicit out-of-scope boundary 1
  - Explicit out-of-scope boundary 2
SOURCES:
  - path/or/url@version-or-sha
TARGET: {env: local, build: <base-sha>, repo: <repo-path>}
ACCEPTANCE:
  - AC1 (machine): Objective, command-verifiable criterion.
  - AC2 (machine): Objective, command-verifiable criterion.
  - AC3 (judgment): Clear qualitative or structural review criterion.
BUDGET_MIN: 20
HARD_LIMIT_MIN: 35
OWNED_FILES: path/to/editable/**
READ_ONLY_FILES: path/to/reference/**
DEPENDS_ON: none | T-YYYYMMDD-00
TIER: low | high | heavy - Short justification
RUNTIME: <runtime-name-from-RUNTIME_MAP>
MODIFIER: micro-fix | code-lite | code-full | qa | none
SKILLS: output-contract, verification-before-completion
```
