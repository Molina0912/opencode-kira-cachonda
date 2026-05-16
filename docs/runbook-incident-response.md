# Runbook — incident response

## Symptom: command bus rejects all writes

1. `./scripts/adadas status` — confirm rule count > 0.
2. Inspect `runtime/logs/audit.jsonl` for the most recent `command.fail` record.
3. The `error` field will name the violated rule id.
4. Either fix the offending content **or** grant a time-bounded exception
   via `runtime.governance.exceptions_store.ExceptionsStore.add(...)`.

## Symptom: orchestrator stuck in a wave

1. Check `ResourceTracker.usage(task_id)` for budget exhaustion.
2. Look for `BudgetExceededError` in the audit log.
3. Replan with smaller-scope subtasks or raise the budget in the DAG.

## Symptom: conflicting outputs from parallel agents

1. `runtime.agents.conflict_resolver.resolve(...)` is invoked automatically.
2. If consensus_strength < 0.3, the `arbiter-agent` is summoned.
3. Manual override: edit `runtime/logs/arbiter/<run-id>.json` decision record.

## Symptom: tests fail in CI but pass locally

1. CI runs against Python 3.10–3.13. Confirm local matches `python --version`.
2. CI sets `ADADAS_*` env vars to repo-relative paths; if you override
   them locally, unset them and retry.
3. Coverage gate is 80 %. If you added new code without tests, that
   alone can fail CI.
