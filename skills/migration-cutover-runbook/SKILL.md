---
name: migration-cutover-runbook
description: Builds zero-downtime migration and cutover runbooks covering dual-write and backfill phases, feature-flag gates, smoke checks, objective rollback triggers, and war-room roles. Use when planning a database/service migration, orchestrating a production cutover, or running a dry-run rehearsal. Do not use when gtm-release-readiness or incident-postmortem-coe is a better fit.
license: MIT
metadata:
  pack: tpm
  roles:
    - tpm
  version: "1.0.0"
---

# Migration Cutover Runbook

## Purpose

Execute high-risk data, infrastructure, or service migrations with zero unplanned downtime and deterministic rollback safety. Sequence pre-flight checks, dual-write/backfill phases, feature-flag traffic shifts, smoke verification, objective rollback triggers, and war-room roles into a single executable runbook.

## When to Use

- Planning a production database migration, service cutover, API version switch, or cloud infrastructure move.
- Running a staging dry-run rehearsal to validate timing, data parity checks, and rollback procedures.
- Coordinating a live cutover war room with explicit go/no-go gates and role responsibilities.
- Do **not** use when coordinating marketing launch announcements, sales enablement, and GTM tiers (`gtm-release-readiness` is a better fit) or analyzing an outage after it occurred (`incident-postmortem-coe` is a better fit).

## Inputs

- **Required**: Source and target systems, cutover window/SLA constraints, migration strategy (dual-write, shadow read, canary, or maintenance window), and key health metrics.
- **Optional**: Approved RFC, dry-run timings, feature-flag names, dashboard links, and on-call/war-room roster.

## Step-by-Step Workflow

1. **Define migration scope and war-room roles**: Assign Incident/Cutover Commander, Execution Lead, Verification Lead, Rollback Owner, and Comms Lead (one role per critical decision).
2. **Specify pre-flight and dry-run gates**: List mandatory prerequisites (backups verified, staging dry-run passed, monitoring alerts active, freeze window confirmed) required for Go/No-Go.
3. **Sequence phased cutover steps**: Break execution into numbered, time-boxed steps (e.g., dual-write enable -> backfill & parity check -> shadow read -> 1%/10%/50%/100% traffic shift -> legacy drain) with exact commands or flag changes and expected duration.
4. **Embed smoke checks after every phase**: Define concrete, fast verification checks (row-count parity, error rate, p95 latency, synthetic transactions) before advancing to the next gate.
5. **Define objective rollback triggers and procedure**: Set numeric abort thresholds (e.g., 5xx > 0.5% for 3m, p95 > 2x baseline, data parity mismatch > 0) and exact step-by-step rollback instructions with maximum rollback time (RTO).
6. **Plan post-cutover soak and cleanup**: Specify the hypercare soak period, legacy decommission criteria, and stakeholder sign-off.
7. **Verify against the Quality Checklist**: Confirm no hardcoded secrets/tokens/passwords, PII, or local machine paths appear in runbook commands.

## Output Template

```markdown
# Migration Cutover Runbook: <System / Data Migration Name>

- **Cutover Commander (TPM)**: <Role / Name> | **Window**: YYYY-MM-DD HH:MM-HH:MM UTC | **Dry-Run Status**: Passed (YYYY-MM-DD)

## 1. War-Room Roles & Communication
| Role | Owner | Responsibility |
|---|---|---|
| Cutover Commander | TPM | Calls Go/No-Go gates and triggers rollback if thresholds breach |
| Execution Lead | Staff Eng | Runs migration scripts and toggles feature flags |
| Verification Lead | SRE / QA | Monitors dashboards, parity checks, and smoke tests |
| Comms Lead | TPM / Ops | Posts status updates to war-room channel and stakeholders |

## 2. Pre-Flight Go / No-Go Checklist (T-24h to T-0)
- [ ] Full snapshot/backup verified and restore tested (RTO confirmed < 15m).
- [ ] Staging dry-run completed end-to-end with timing logged.
- [ ] Dashboards and paging alerts live for error rate, p95 latency, replication lag, and parity.
- [ ] Rollback feature flags and reverse-sync path tested; no secrets hardcoded in scripts.

## 3. Phased Execution Sequence
| Step | Time | Phase / Action | Owner | Verification / Smoke Check | Gate |
|---|---|---|---|---|---|
| 1 | T+00m | Enable `dual_write_v2` flag | Exec Lead | Write error rate < 0.01%; dual-write lag < 1s | Go/No-Go |
| 2 | T+15m | Run backfill job & parity diff | Exec Lead | Row count & checksum diff = 0 across sample | Go/No-Go |
| 3 | T+45m | Shift read traffic: 1% -> 10% -> 50% | Exec Lead | p95 <= 120ms; 5xx < 0.1%; synthetic checkout passes | Go/No-Go |
| 4 | T+90m | Shift read/write traffic to 100% | Exec Lead | 15m clean soak; zero critical alerts | Go/No-Go |
| 5 | T+120m | Disable legacy writes; enter 48h soak | Exec Lead | Legacy queue drained; comms posted | Complete |

## 4. Objective Rollback Triggers & Procedure
- **Automatic Abort Thresholds**: Any 5xx > 0.5% for 3 consecutive minutes; p95 latency > 2x baseline for 5m; data parity mismatch > 0; or Commander call.
- **Rollback Steps (Target RTO <= 10m)**:
  1. Set `read_traffic_v2` flag to `0%` (revert reads to legacy).
  2. Disable `dual_write_v2` if target store is degraded; preserve write-ahead log for replay.
  3. Run smoke verification on legacy path and post rollback notice in war-room channel.

## 5. Post-Cutover Soak & Decommission Criteria
- **Soak Period**: 48 hours of clean SLOs before removing rollback flags or archiving legacy tables.
- **Verification Metrics**: Error rate `< 0.05%`, p95 latency within `10%` of baseline, zero data parity drift.
- **Legacy Cleanup**: Remove `dual_write_v2` flag, archive legacy tables after retention window, and update architecture docs.
- **Sign-Off**: Commander + SRE Lead confirm closure and archive execution log.
- **Comms Closure**: Post final "Cutover Complete & Soak Passed" update to engineering and stakeholder channels.
```

## Quality Checklist

- [ ] War-room roles are clearly assigned with a single Cutover Commander for Go/No-Go and rollback calls.
- [ ] Pre-flight checklist verifies backups, staging dry-run, monitoring, and rollback readiness.
- [ ] Every execution phase is time-boxed and paired with an explicit smoke check before advancing.
- [ ] Rollback triggers are numeric/objective and paired with a tested step-by-step rollback procedure.
- [ ] No real credentials, API tokens, production passwords, customer PII, or local machine paths appear.

## Anti-Patterns

- **Big-bang cutover without gates**: Flipping 100% of traffic in one step with no canary, parity check, or soak window.
- **Subjective rollback criteria**: Saying "roll back if things look bad" instead of numeric error/latency/parity thresholds.
- **Untested rollback path**: Assuming rollback works without rehearsing it during the staging dry-run.
- **Embedding secrets in runbooks**: Pasting raw connection strings, tokens, or passwords into runbook commands.

## Next Skills

- `acceptance-criteria`: Verify operational readiness and post-cutover acceptance criteria before closing the migration.
- `incident-postmortem-coe`: Run a blameless postmortem immediately if a rollback or customer-impacting incident occurs.
- `stakeholder-alignment-comms`: Send the cutover completion notice and soak-period summary to stakeholders.
- `decision-log-adr`: Record any emergency scope or rollback waivers made during the cutover window.
