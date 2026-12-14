# Escalation Decision Packet Template

Send one batched Decision Packet to `{OWNER}` (via Orchestrator) when a task hits `RESEND > 2`, a spec conflict, or requires `{OWNER}` approval.

```yaml
DECISION_NEEDED: One-sentence statement of the exact decision required.
CONTEXT: 2-3 lines of essential background and TASK_ID reference.
CHECKED:
  - Fact or verification already completed (with path/evidence)
OPTIONS:
  - Option A: Short description, cost/risk trade-off
  - Option B: Short description, cost/risk trade-off
RECOMMENDATION: Option A — 1-sentence rationale.
IF_NO_DECISION: What happens by default (e.g., task remains paused/BLOCKED).
DEADLINE: YYYY-MM-DD HH:MM {TZ} (or "none")
```
