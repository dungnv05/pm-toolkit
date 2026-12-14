# Multi-Agent Operating System — Workflow & Guardrails

**Related:** [README.md](./README.md) | [ROSTER.md](./ROSTER.md) | [model-tiers.example.md](./model-tiers.example.md)

---

## 1. End-to-End Workflow

```mermaid
flowchart TD
    A[Request / Goal] --> B[Orchestrator: Scope & Write TASK_BRIEF]
    B --> C{Select Modifier}

    C -->|micro-fix| M1[Engineer: Edit <=1 non-logic file + Commit]
    M1 --> M2[TA Single Gate + 3L Security]
    M2 --> ACC[Orchestrator: Verify Evidence & Accept]

    C -->|code-lite| L1[Engineer: Edit <=3 low-risk files + Test Once + Commit]
    L1 --> L2[TA + 3L Security]
    L2 --> L3[QA on Brief ACs]
    L3 --> ACC

    C -->|code-full| F1[TA Brief Review]
    F1 --> F2[Engineer: Implement + Cross-Model Self-Review + Test Once + Commit]
    F2 --> F3[TA Diff Review]
    F3 --> F4[Security Diff Review]
    F4 --> F5{CODE_CHANGED_AFTER_TA?}
    F5 -->|yes| F6[TA Final Diff Review]
    F5 -->|no| F7[Skip TA Final]
    F6 --> F8[QA on Final Commit SHA]
    F7 --> F8
    F8 --> ACC

    C -->|qa| Q1[QA: Coverage Manifest & Verification]
    Q1 --> ACC

    C -->|none| N1[Specialist: Research / Spec / Docs]
    N1 --> ACC

    ACC --> OWN[Owner Approval for Merge / Release]
```

> **Fast Lane (Post-Pilot):** Enabled only after Pilot 1 and Pilot 2 pass (see [README.md](./README.md#6-rollout--pilot-checklist)). Fast Lane allows `micro-fix` and `code-lite` tasks to skip TA brief review and proceed directly to execution.

---

## 2. Five Workflow Modifiers

| Modifier | Scope & Eligibility | Gate Sequence |
|---|---|---|
| `micro-fix` | `<= 1` non-logic copy, CSS, or doc file; `TIER: low` | Commit -> TA single gate (+ 3-line security check) -> Orchestrator accept |
| `code-lite` | `<= 3` files; `TIER: low`; zero auth, secrets, API, schema, deploy, or dependency changes | Commit once -> TA (+ 3-line security check) -> QA on brief ACs -> Orchestrator accept |
| `code-full` | Multi-file, logic, architecture, security-sensitive, or public-repo changes | TA brief review -> Code + Cross-Model Self-Review + Test Once + Commit -> TA diff -> Security diff -> Conditional TA Final (skip on zero-diff) -> QA on final SHA -> Orchestrator accept -> `{OWNER}` merge |
| `qa` | Standalone testing, regression, or release verification | QA Coverage Manifest + verification on target SHA -> Orchestrator accept |
| `none` | Research, PRD, TRD, design, or ops documentation | Specialist execution -> Orchestrator accept |

---

## 3. Token-Efficiency Guardrails

1. **Cross-model read-only self-review (`code-full`):** Before committing, Engineer runs a read-only self-review (ideally with a second model family) to catch obvious defects before paying for gate rounds.
2. **Fixed gate order:** Always run `TA -> Security -> Conditional TA Final -> QA`. Never run QA before TA and Security pass.
3. **Direct `Engineer <-> Gate` fix loop (`<= 2` rounds):** For pure technical `REQUEST_CHANGES` / `CAUTION` / `BLOCK` with no AC or scope change, Engineer loops directly with the blocking gate (max 2 rounds). Notify Orchestrator only on pass or `STATUS: BLOCKED`.
4. **Zero-diff `TA Final` skip:** If Security requests no code changes (`CODE_CHANGED_AFTER_TA: no`), skip `TA Final` and proceed straight to QA.
5. **Single-run commit-SHA verification:** Engineer runs lint, typecheck, build, and tests **once** on the final working tree before committing. Gates verify against that exact `COMMIT_SHA`.
6. **Compact gate log (`<= 15 lines`):** Append all gate verdicts for a task into one shared file (`reviews/<TASK_ID>-gates.md`) using [compact-verdict.md](./templates/compact-verdict.md).
7. **Workflow-first quiet progress:** Inside automated workflows, emit only structured contract outputs—no chatty preambles, recaps, or redundant attachments.

---

## 4. Runtime Execution, Model Tiers, Retry & 90% Safe-Stop

### Runtime Isolation & Standard Wrapper

- **`{RUNTIME_MAP}` isolation:** Map each role/job to an isolated runtime profile and workspace boundary.
- **Fallback chain:** `{RUNTIME_PRIMARY} -> {RUNTIME_FALLBACK} -> STATUS: BLOCKED`.
- **Pinned versions + hash check:** Pin runtime binaries/images and verify checksums before execution.
- **No unsafe bypass flags:** Never invoke runtimes with `--yolo`, `--force`, or `--skip-permissions`.
- **Standard wrapper (`run_task.sh`):** Invoke execution runtimes via a single auditable wrapper:
  ```bash
  scripts/run_task.sh     --task-id T-YYYYMMDD-01     --tier low     --workspace /path/to/workspace     --budget-min 25     --prompt-file briefs/T-YYYYMMDD-01.md
  ```
  The wrapper enforces wall-clock limits and writes a structured `result.json`.
- **Turn cap & parallelism:** Max 2 runtime turns per dispatch. Enforce single-owner repo parallelism (never run two writers concurrently in the same git working tree).

### Model Tiers

Use `model-tiers.md` (created from [model-tiers.example.md](./model-tiers.example.md)) as the single source of truth for `low`, `high`, and `heavy` model IDs.

### Budget, Preflight, Idempotent Retry & 90% Safe-Stop

- **Step 0 Preflight (`BUDGET_MIN >= 15`):** Before editing, verify repo state, branch/HEAD, required tools, and source files. Fail fast if prerequisites are missing.
- **Idempotent Retry:**
  - Known transient infra errors (network timeout, rate limit): retry up to **2 times** only if the operation is idempotent or state is clean.
  - Product/test assertion failures: **do not blindly retry**—diagnose the root cause.
  - Side-effecting operations: require explicit idempotency keys or clean state verification before any retry.
- **90% Safe-Stop:** When elapsed time reaches 90% of `HARD_LIMIT_MIN` (or context/budget nears exhaustion), stop new work, save a clean `RESUME.md` (completed items, current state, exact next command), update `{LEDGER}` honestly, and return `STATUS: BLOCKED` or `PARTIAL`.

---

## 5. QA Coverage Manifest Checklist

Before issuing a `PASS` verdict on `code-lite`, `code-full`, or `qa` tasks, QA verifies:

- [ ] Target `COMMIT_SHA` matches the exact SHA approved by TA and Security.
- [ ] Every `(machine)` AC has reproducible command output (exit code + counts).
- [ ] Every `(judgment)` AC has explicit inspection notes and evidence pointers.
- [ ] Negative/edge cases and regression blast radius are checked.
- [ ] Zero `NOT RUN` or `BLOCKED` items are marked as `PASS`.
- [ ] Working tree is clean and no untracked artifacts or secrets were left behind.
