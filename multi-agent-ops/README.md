# Multi-Agent Operating System — Starter Setup Kit (v2)

A modular, tool-agnostic operating system for running a multi-agent engineering and product team with strict role boundaries, lean task briefs, token-efficient review gates, and human-in-the-loop safety guardrails.

---

## Quick Start

1. **Configure placeholders** in [ROSTER.md](./ROSTER.md) and [WORKFLOW.md](./WORKFLOW.md) using the 10 placeholders below.
2. **Copy and customize model tiers**: copy [model-tiers.example.md](./model-tiers.example.md) to `model-tiers.md` in your workspace and fill in your runtime model IDs.
3. **Create your agents** using the 8 copy-paste starter prompts in [prompts/](./prompts/orchestrator.md) (`orchestrator`, `engineer`, `technical-architect`, `security`, `qa`, `ba`, `product-designer`, `pm-tracker`).
4. **Use the 6 standard templates** in `templates/`:
   - [task-brief.md](./templates/task-brief.md) — 16-field `TASK_BRIEF` (`<= 50 lines`)
   - [report.md](./templates/report.md) — Agent Output Contract (`REPORT`)
   - [compact-verdict.md](./templates/compact-verdict.md) — Compact Gate Verdict (`<= 15 lines` when `MUST_FIX: 0`)
   - [decision-packet.md](./templates/decision-packet.md) — Escalation Decision Packet
   - [skills-index.md](./templates/skills-index.md) — On-demand skill loading index
   - [repo-agents.md](./templates/repo-agents.md) — Generic repo `AGENTS.md` starter (`<= 40 lines`)
5. **Run Pilot 1 and Pilot 2** from the [Rollout & Pilot Checklist](#rollout--pilot-checklist) before enabling Fast Lane or automated routines.

---

## 1. Configuration Placeholders & Two-Layer Architecture

### Two-Layer Principle

Separate the **Orchestration Layer** from the **Execution Layer**:

- **Orchestration Layer** (`{ORCHESTRATOR_TOOL}`): Agents that scope work, write `TASK_BRIEF` files, invoke execution runtimes, verify evidence, and report to `{OWNER}`.
- **Execution Layer** (`{RUNTIME_PRIMARY}` / `{RUNTIME_FALLBACK}`): Worker runtimes that research, write specs, implement code, review diffs, and run tests.

> If your platform combines both layers in one tool, preserve the role boundary: the Orchestrator delegates execution to a dedicated sub-agent or worker session with a `TASK_BRIEF` and never executes production work itself.

### 10 Configuration Placeholders

Replace these placeholders when adapting the kit to your environment:

| Placeholder | Meaning |
|---|---|
| `{OWNER}` | Human decision-maker and final approver |
| `{ORCHESTRATOR_TOOL}` | Platform or tool hosting the coordination agents |
| `{RUNTIME_PRIMARY}` / `{RUNTIME_FALLBACK}` | Primary and fallback execution runtimes |
| `{RUNTIME_MAP}` | Mapping of roles/jobs to isolated runtime profiles |
| `{WORK_DIRS}` | Allowed workspace and repository directories |
| `{MODEL_MAP}` | Path to your `model-tiers.md` single source of truth |
| `{LEDGER}` | Path or table for the Task Ledger |
| `{CHANNELS}` | Team channels/rooms for coordination and digests |
| `{BUDGET_GUARD}` | Wall-clock and cost/quota enforcement policy |
| `{TZ}` | Team timezone for schedules, digests, and timestamps |

---

## 2. Core Playbook Files

| File | Contents |
|---|---|
| [ROSTER.md](./ROSTER.md) | Global Instructions (10 Core Rules), 8-role roster, strict deliverable ownership, shared skills, and Permissions / Security / Secret Hygiene |
| [WORKFLOW.md](./WORKFLOW.md) | Workflow Mermaid diagram, 5 modifiers (`micro-fix`, `code-lite`, `code-full`, `qa`, `none`), token-efficiency guardrails, runtime execution, retry/90% Safe-Stop, and QA Coverage Manifest Checklist |
| [model-tiers.example.md](./model-tiers.example.md) | Example `low` / `high` / `heavy` model tier mapping, cross-model self-review note, and standing heavy-tier approval rule |
| [templates/task-brief.md](./templates/task-brief.md) | 16-field `TASK_BRIEF` template (`<= 50 lines`) |
| [templates/report.md](./templates/report.md) | Agent Output Contract (`REPORT`) template |
| [templates/compact-verdict.md](./templates/compact-verdict.md) | Compact Gate Verdict template (`<= 15 lines`) |
| [templates/decision-packet.md](./templates/decision-packet.md) | Escalation Decision Packet template |
| [templates/skills-index.md](./templates/skills-index.md) | On-demand skill loading index template |
| [templates/repo-agents.md](./templates/repo-agents.md) | Generic repo `AGENTS.md` starter template (`<= 40 lines`) |

---

## 3. Task Ledger Schema & Operating KPIs

### 12-Column Task Ledger Schema

Maintain one row per task (`1 task = 1 brief + 1 ledger row`) in `{LEDGER}`:

| Column | Description |
|---|---|
| `task_id` | Unique task identifier (e.g., `T-YYYYMMDD-01`) |
| `title` | Short imperative task title |
| `modifier` | Workflow lane (`micro-fix`, `code-lite`, `code-full`, `qa`, `none`) |
| `tier` | Model tier (`low`, `high`, `heavy`) |
| `owner_role` | Primary executing role |
| `status` | `QUEUED`, `IN_PROGRESS`, `IN_REVIEW`, `BLOCKED`, `DONE`, `CANCELLED` |
| `brief_path` | Relative path to `briefs/<TASK_ID>.md` |
| `commit_sha` | Final verified commit SHA (or `none` for non-code tasks) |
| `wall_clock_min` | Actual wall-clock minutes spent |
| `resend_count` | Number of review/fix loop resends (`<= 2`) |
| `cost_estimate` | Estimated token/API cost in USD |
| `accepted_at` | ISO-8601 timestamp in `{TZ}` when accepted |

### 6 Core Operating KPIs

| KPI | Priority | Definition |
|---|---|---|
| **Cost per accepted outcome** | Primary | Total token/runtime cost divided by accepted tasks |
| **Time to acceptance** | Core | Wall-clock duration from brief creation to Orchestrator acceptance |
| **Handoffs & rework** | Core | Average handoffs and `RESEND` rounds per task |
| **Coverage gap** | Core | Percentage of accepted tasks missing machine-checked AC evidence |
| **Gate escape** | Core | Post-acceptance defects that bypassed TA, Security, or QA gates |
| **`{OWNER}` intervention** | Core | Count of manual `{OWNER}` escalations per week |

---

## 4. Channels / Rooms & Sample Routines

### Room Decisions Pattern

For every active coordination channel in `{CHANNELS}`, maintain a lightweight `decisions.md` log (date, topic, decision, owner, link to `TASK_ID`) so agents read structured decisions instead of scanning raw chat history.

### 5 Sample Routines

| Routine | Cadence | Owner | Purpose |
|---|---|---|---|
| **Mention Watcher** | Event / every 5-15m | Orchestrator | Pick up `@` mentions, triage into `TASK_BRIEF`, or route to the right specialist |
| **Channel Sweep** | Daily | PM / Tracker | Reconcile open threads against `{LEDGER}` and flag stale items |
| **Morning Digest** | Daily (morning `{TZ}`) | PM / Tracker | Send `{OWNER}` a concise summary: Done, In Progress, Blocked, Decisions Needed |
| **Weekly Ledger Audit** | Weekly | PM / Tracker + Orchestrator | Compute the 6 KPIs, review `DEFECT_CAUSE` trends, and propose rule updates |
| **Usage / Quota Watch** | Daily or threshold-based | Orchestrator | Monitor `{BUDGET_GUARD}` and runtime quota; alert before hitting hard limits |

---

## 5. Recommended Workspace Directory Layout

```text
<WORKSPACE>/
└── agent-ops/
    ├── ROSTER.md
    ├── WORKFLOW.md
    ├── CHANGELOG.md
    ├── model-tiers.md
    ├── ledger.csv
    ├── briefs/
    │   └── T-YYYYMMDD-01.md
    ├── specs/
    │   └── T-YYYYMMDD-01-spec.md
    ├── reports/
    │   └── T-YYYYMMDD-01-engineer.md
    ├── reviews/
    │   └── T-YYYYMMDD-01-gates.md
    ├── templates/
    │   ├── task-brief.md
    │   ├── report.md
    │   ├── compact-verdict.md
    │   ├── decision-packet.md
    │   ├── skills-index.md
    │   └── repo-agents.md
    ├── prompts/
    │   ├── orchestrator.md
    │   ├── engineer.md
    │   ├── technical-architect.md
    │   ├── security.md
    │   ├── qa.md
    │   ├── ba.md
    │   ├── product-designer.md
    │   └── pm-tracker.md
    └── scripts/
        └── run_task.sh
```

---

## 6. Rollout & Pilot Checklist

- [ ] Replace all 10 placeholders and create `model-tiers.md` from [model-tiers.example.md](./model-tiers.example.md).
- [ ] Create the Orchestrator and specialist agents in `{ORCHESTRATOR_TOOL}` using the 8 files in `prompts/`.
- [ ] Load Global Instructions from [ROSTER.md](./ROSTER.md) into every agent.
- [ ] Initialize `{LEDGER}`, copy the 6 templates, and install `scripts/run_task.sh`.
- [ ] Configure runtime isolation (`{RUNTIME_MAP}`), pin versions/hashes, and obtain a `Security SAFE` sign-off.
- [ ] Run **Pilot 1**: a read-only research or audit task at `TIER: low` and verify end-to-end brief, report, and ledger logging.
- [ ] Run **Pilot 2**: a small code task through the full review gate sequence (`TA -> Security -> QA`) and verify commit-SHA evidence.
- [ ] Record baseline KPIs from both pilots; enable **Fast Lane** and automated **Routines** only after both Pilots pass.
- [ ] Conduct a 2-week rule review and record any playbook updates in `CHANGELOG.md`.
