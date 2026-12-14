---
name: incident-postmortem-coe
description: Leads blameless incident postmortems and Correction of Error (COE) reviews with precise timelines, customer impact, 5 Whys root cause analysis, contributing factors, and SLA-bound preventive action items. Use when closing a production outage, Sev1/Sev2 incident, or near-miss reliability event. Do not use when delivery-governance-retro or offshore-qa-uat-bridge is a better fit.
license: MIT
metadata:
  pack: tpm
  roles:
    - tpm
  version: "1.0.0"
---

# Incident Postmortem & COE

## Purpose

Turn production incidents and near-misses into durable reliability improvements without blame. Reconstruct an exact UTC timeline, quantify customer and business impact, run a rigorous 5 Whys root cause analysis, separate contributing factors from symptoms, and lock in SLA-bound preventive action items with named owners.

## When to Use

- Writing a blameless postmortem or Correction of Error (COE) document after a Sev1/Sev2 production outage or data incident.
- Analyzing a high-severity near-miss where only luck or manual intervention prevented customer impact.
- Driving engineering leadership review of systemic reliability gaps and preventive action SLAs.
- Do **not** use when running a sprint/project phase-closure retrospective (`delivery-governance-retro` is a better fit) or triaging pre-release QA/UAT defects (`offshore-qa-uat-bridge` is a better fit).

## Inputs

- **Required**: Incident summary, severity, detection/mitigation/resolution timestamps (UTC), customer/system impact metrics, and technical root cause notes.
- **Optional**: War-room chat logs, alert/dashboard snapshots, recent deploy/PR IDs, and prior related postmortems.

## Step-by-Step Workflow

1. **Quantify impact and incident metrics**: Record severity, total duration, Time to Detect (TTD), Time to Mitigate (TTM), Time to Resolve (TTR), affected customers/requests, and SLA/SLO burn.
2. **Reconstruct a precise UTC timeline**: Log factual, timestamped events from trigger/change through detection, escalation, mitigation, and full recovery (no speculation or blame).
3. **Run 5 Whys root cause analysis**: Trace the chain from the immediate trigger to the underlying systemic gap (tooling, guardrails, testing, alerting, or process), stopping only at an actionable system cause.
4. **Separate contributing factors and what went well**: Identify amplifying factors (e.g., noisy alerts, missing runbook) alongside effective response behaviors worth preserving.
5. **Define SLA-bound preventive actions**: Create concrete engineering/process action items categorized as `Prevent`, `Detect`, or `Mitigate`, each with a single owner, priority/SLA due date, and ticket ID.
6. **Verify against the Quality Checklist**: Ensure 100% blameless language, verified timestamps, and zero credentials, customer PII, raw logs with tokens, or local machine paths.

## Output Template

```markdown
# Incident Postmortem / COE: <Incident Title>

- **Incident ID**: INC-YYYY-NNN | **Severity**: Sev1 / Sev2 | **Date**: YYYY-MM-DD | **Author**: <Role / Name>
- **Status**: Draft / Reviewed / Actions Tracked

## 1. Executive Summary & Impact
- **Summary**: <2-3 factual sentences on what happened, root cause, and how it was mitigated>
- **Customer Impact**: <e.g., 14% of checkout requests returned 503 for 28 minutes; ~1,200 failed orders>
- **Key Metrics**: **TTD**: `6m` | **TTM**: `22m` | **TTR**: `28m` | **SLO Error Budget Burn**: `18%`

## 2. Incident Timeline (UTC)
| Time (UTC) | Event / Action | Source |
|---|---|---|
| 14:02 | Deploy `rel-2026.12.14` rolled out connection-pool config change | CI/CD |
| 14:08 | Pager alert fired: Checkout API 5xx > 1% | Alerting |
| 14:12 | On-call declared Sev1 and opened war room | Incident Cmd |
| 14:24 | Rollback to `rel-2026.12.13` initiated | On-Call Eng |
| 14:30 | Error rate returned to < 0.05%; incident mitigated and resolved | Monitoring |

## 3. Root Cause Analysis (5 Whys)
1. **Why did checkout fail?** Checkout API exhausted its database connection pool and returned 503s.
2. **Why was the pool exhausted?** `rel-2026.12.14` lowered max connections per pod from 50 to 10.
3. **Why did that config ship to production?** Staging load tests ran at 5% of production concurrency.
4. **Why wasn't the regression caught during rollout?** Canary stage lacked an automated connection-pool saturation gate.
5. **Why was there no automated gate?** Deploy pipeline only checked HTTP 5xx over 2m, which lagged pool saturation.

## 4. Contributing Factors & What Went Well
- **Contributing Factors**: Missing config-bounds validation in CI; staging traffic parity gap.
- **What Went Well**: Alert fired within 6 minutes; one-click rollback restored service in 6 minutes.

## 5. Preventive Action Items (SLA-Bound)
| ID | Category | Action Item | Owner | Priority / SLA | Ticket |
|---|---|---|---|---|---|
| AI-01 | Prevent | Add CI schema bounds check for DB pool settings | Platform Eng | P1 (7 days) | ENG-101 |
| AI-02 | Detect | Add pool-saturation metric gate to canary pipeline | SRE | P1 (14 days) | SRE-204 |
| AI-03 | Mitigate | Document pool-exhaustion triage in Checkout runbook | Service Owner | P2 (30 days) | DOC-088 |

## 6. Review & Sign-Off
- **COE Review Date**: YYYY-MM-DD | **Facilitator**: <TPM / SRE Role>
- **Participating Teams**: <Checkout Eng, Platform Eng, SRE>
- **Action Tracking Cadence**: P1 items reviewed weekly until verified closed in production.
- **Redaction Verification**: Confirmed zero auth tokens, customer PII, or internal credentials in timeline/logs.
```

## Quality Checklist

- [ ] Impact is quantified with TTD, TTM, TTR, customer scope, and SLO burn.
- [ ] Timeline uses consistent UTC timestamps and factual, blameless wording.
- [ ] 5 Whys reaches an actionable systemic root cause rather than stopping at "human error."
- [ ] Every preventive action item is categorized (`Prevent`/`Detect`/`Mitigate`) with a single owner, SLA due date, and tracking ticket.
- [ ] No raw secrets, auth tokens, customer PII, or local machine paths appear in the document or pasted logs.

## Anti-Patterns

- **Blaming individuals**: Concluding "engineer made a typo" instead of fixing missing CI guardrails or canary checks.
- **Action items without SLAs or tickets**: Listing "improve testing" with no owner, deadline, or tracking link.
- **Skipping TTD/TTM metrics**: Omitting detection and mitigation times, which hides observability and rollback bottlenecks.
- **Leaking sensitive data**: Pasting unredacted production logs, customer emails, or tokens into the postmortem.

## Next Skills

- `migration-cutover-runbook`: Harden rollout gates and rollback triggers based on lessons from this incident.
- `eng-program-metrics`: Feed TTD/TTM, incident count, and P1 action-item SLA closure into program reliability metrics.
- `stakeholder-alignment-comms`: Share a concise, customer-safe incident summary and remediation timeline with leadership.
- `decision-log-adr`: Record any architectural reliability investments prioritized as a result of this COE.
