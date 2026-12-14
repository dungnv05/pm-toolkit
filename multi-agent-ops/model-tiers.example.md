# Model Tiers Configuration (Example)

Copy this file to `model-tiers.md` in your `agent-ops/` directory and replace `<PROVIDER>/<MODEL_ID>` with your actual runtime model identifiers. `model-tiers.md` is the **single source of truth** referenced by `{MODEL_MAP}`.

---

## Tier Mapping

| Tier | Default Use Cases | Primary Model | Fallback Model | Approval |
|---|---|---|---|---|
| `low` | Deterministic edits, docs, formatting, simple bug fixes, routine sweeps, basic QA checks | `<PROVIDER>/<LOW_MODEL_ID>` | `<PROVIDER>/<LOW_FALLBACK_ID>` | Autonomous |
| `high` | Complex architecture, multi-file engineering, security audits, PRD/TRD authoring, tricky debugging | `<PROVIDER>/<HIGH_MODEL_ID>` | `<PROVIDER>/<HIGH_FALLBACK_ID>` | Autonomous |
| `heavy` | High-stakes system redesign, deep incident forensics, or tasks explicitly requiring frontier reasoning | `<PROVIDER>/<HEAVY_MODEL_ID>` | `<PROVIDER>/<HEAVY_FALLBACK_ID>` | **Requires `{OWNER}` approval** |

---

## Cross-Model Self-Review Note

For `code-full` tasks, configure a **second model family** (different provider or model lineage from the primary implementation model) for the read-only cross-model self-review step before committing. This reduces blind spots without adding an extra human or gate round.

---

## Standing Heavy-Tier Approval Rule

- Agents must **never** escalate to `heavy` silently.
- Any `TASK_BRIEF` requesting `TIER: heavy` must include explicit `{OWNER}` approval (or a standing written policy in `ROSTER.md` naming the exact job types pre-approved for `heavy`).
- Every [report.md](./templates/report.md) and [compact-verdict.md](./templates/compact-verdict.md) must declare the **actual** model ID used.
