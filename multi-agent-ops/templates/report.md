# Agent Output Contract (`REPORT`) Template

`STATUS:` must appear on line 1. Pass file paths only; never dump raw logs or attach files already stored in the shared workspace.

```yaml
STATUS: DONE | PARTIAL | BLOCKED
TASK_ID: T-YYYYMMDD-01
SUMMARY: 1-3 concise sentences stating what was accomplished and verified.
COMMIT_SHA: <40-char-sha-or-none>
ACCEPTANCE:
  - AC1: PASS | FAIL | BLOCKED | NOT RUN - Concrete command/check evidence
  - AC2: PASS | FAIL | BLOCKED | NOT RUN - Concrete command/check evidence
  - AC3: PASS | FAIL | BLOCKED | NOT RUN - Concrete inspection evidence
ARTIFACTS:
  - relative/path/to/artifact-or-report.md
MODEL: <actual-provider/model-id>
RUN: {runtime: <runtime-name>, wall_clock_min: 12, resends: 0}
GAPS_RISKS: none | Concise list of remaining risks or unchecked areas
DEFECT_CAUSE: none | Root cause if this was a bug fix or rework round
NEXT_ACTION: Ready for TA diff review | Escalate Decision Packet to Orchestrator
```
