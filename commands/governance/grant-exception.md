---
description: Grant a time-bounded exception to a rule.
agent: master-orchestrator
---

Add a record to `runtime/logs/exceptions.json` via
`runtime.governance.exceptions_store.ExceptionsStore.add(...)`.

Required fields:

- `rule_id`
- `reason` (≥ 20 chars; auto-generated reasons rejected)
- `expires` (ISO date, ≤ 90 days from today)
- `approved_by` (caller identity)

Reject if `expires` is more than 90 days out or if `rule_id` belongs to
the `critical` category (those exceptions require human-in-the-loop).
