# Compact Gate Verdict Template (`<= 15 Lines`)

Append one verdict block per gate into the shared gate log `reviews/<TASK_ID>-gates.md`. When `MUST_FIX: 0`, keep the entire block to `<= 15 lines`.

```yaml
STATUS: DONE
TASK_ID: T-YYYYMMDD-01
VERDICT: APPROVE | REQUEST_CHANGES | SAFE | CAUTION | BLOCK | PASS | FAIL
COMMIT_SHA: <40-char-sha-or-brief-only>
CODE_CHANGED_AFTER_TA: yes | no | n/a
CHECKS_RUN: Short comma-separated list of checks executed
MUST_FIX: 0
SHOULD_FIX: none | 1-2 short non-blocking notes
ARTIFACTS:
  - reviews/T-YYYYMMDD-01-gates.md
MODEL: <actual-provider/model-id>
TIME: YYYY-MM-DDTHH:MM:SSZ (wall_clock_min: 3)
```
