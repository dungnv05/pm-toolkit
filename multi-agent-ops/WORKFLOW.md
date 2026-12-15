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
7. **Workflow-first quiet progress & thread-safe routing:**
   - *Main chat:* Default user-started code/UI tasks to the automated workflow runner (`run_workflow`) for zero mid-gate chat noise, emitting only structured contract outputs—no chatty preambles, recaps, or redundant attachments.
   - *Side threads:* Do **not** invoke `run_workflow` when the workflow runner routes agent/notify outputs back to Main chat; instead orchestrate the exact same gate lane directly via teammate messages (`send_message` with `expectsReply: true`) and 1-line gate transitions so all progress, attachments, and final acceptance stay inside that side thread.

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
---

## 6. Operational Guardrails (Proven Upgrades)

- **Validator `>= 3` broken-fixture proof:** Any validator or verification-script change must include at least 3 broken fixtures proving the validator catches real failure modes (not just happy-path passes).
- **`5-8L` path-only handoffs & workspace-staged evidence:** Keep cross-agent handoffs to 5–8 lines (`brief_path`, `commit_sha`, forbidden scope, expected contract). Pass paths only—never attach `.md` files already in the shared workspace; stage logs, reports, and screenshots in the workspace.
- **Two-mode quiet progress:**
  - *Teammate-delegated turns:* Emit zero user-facing preamble or progress chatter; send only the required structured handoff/contract reply to the requesting agent.
  - *Automated workflow steps:* Return only the required structured answer fields concisely with zero conversational filler.
- **Optional parallel visual asset benchmark at QA:** For UI or visual-asset deliverables, QA may run a parallel visual benchmark (comparing rendered screenshots against approved references/specs) alongside functional checks.
- **Pre-exec Security `SAFE` on permission, script, or skill changes:** Require a `Security SAFE` verdict *before* executing any task that modifies permissions, executable scripts, or live agent skills.

---

## 7. Authoring & Execution Guardrails

- **Repo `AGENTS.md` (`<= 40 lines`):** Keep per-repository agent guides at or under 40 lines using [templates/repo-agents.md](./templates/repo-agents.md). Include only verified manifest commands, a compact repo map, and `Always` / `Ask First` / `Never` boundaries—zero local paths, secrets, or personal identifiers.
- **Pre-commit self-healing (`<= 2` rounds):** Before committing, Engineer may fix local lint, typecheck, build, or test stderr for at most **2 local rounds** and must stop immediately on **2x identical errors** (`STATUS: BLOCKED`). **Never** relax tests, linters, CSP/security headers, or acceptance criteria to make checks pass.
  - *Boundary example (Pass vs. Fail):* **Pre-commit self-healing** is Engineer fixing a genuine syntax or unit-test error locally *before* `git commit` (`<= 2` rounds, without weakening assertions/CSP/ACs). **Post-commit gate `RESEND`** is Engineer fixing a `REQUEST_CHANGES`, `CAUTION`, or `BLOCK` finding from independent TA/Security/QA *after* commit (`<= 2` rounds). Keep these two budgets separate and never conflate them.
- **Reverse-interview + `1-2` boundary examples:** When a request is ambiguous, Orchestrator asks 1 batched reverse-interview before drafting `TASK_BRIEF`. For `(judgment)` ACs or Skill rules, include 1–2 concrete pass/fail boundary examples.
- **Skill real-task eval + anti-bloat gate:** Never promote untested edits directly to live skills. Draft proposed skill deltas (`<= 15` lines, anti-bloat cap) and pass a real-task eval checklist before revising any live skill.