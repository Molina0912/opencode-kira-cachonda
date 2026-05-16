---
description: Audit the active rule set against the proposed action plan.
agent: master-orchestrator
---

For each step in the current plan:

1. Determine its scope (`command`, `file_write`, `shell_exec`, ...).
2. Call `RuleEngine.evaluate(scope, ctx)`.
3. Aggregate violations and warnings.
4. If any blocking violation has no active exception → refuse the plan and
   return a `governance.refusal` report.

Output:

```jsonc
{
  "evaluated_steps": 12,
  "violations": [ ... ],
  "warnings":   [ ... ],
  "verdict":    "ALLOW|REFUSE",
  "active_exceptions": [ ... ]
}
```
