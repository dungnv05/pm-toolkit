# Repository Agent Guide (`AGENTS.md`)

> Starter template (`<= 40 lines`). Keep repo-specific rules concise, verified against the repo manifest, and free of local paths, secrets, or personal identifiers.

## Verified Commands

Replace with exact scripts from `package.json`, `pyproject.toml`, or `Makefile`:

- **Install:** `<install-command>`
- **Lint / Typecheck:** `<lint-and-typecheck-command>`
- **Build:** `<build-command>`
- **Test:** `<test-command>`

## Repo Map

- `src/` — Application or library source code
- `tests/` — Unit, integration, and E2E test suites
- `docs/` — Architecture notes, specs, and operational guides
- `scripts/` — Automation, validation, and release helpers

## Boundaries

### Always
- Run verified lint, typecheck, build, and test commands once before committing.
- Keep edits strictly within `OWNED_FILES` and follow existing code conventions.
- Use feature branches for all changes and report the exact `COMMIT_SHA` and test outputs.

### Ask First
- Adding or upgrading third-party dependencies, changing APIs/schemas, or editing CI/CD and deploy configs.
- Modifying auth, permissions, CSP/security headers, or public-facing contracts.

### Never
- Relax tests, linters, CSP/security headers, or acceptance criteria to make checks pass.
- Commit secrets, tokens, credentials, local machine paths, or personal identifiers.
- Merge or push directly to the default branch without `{OWNER}` approval.