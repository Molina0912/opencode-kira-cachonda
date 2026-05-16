---
name: observability-stack
description: Drop-in observability: structured logging (JSON), OpenTelemetry traces, RED metrics, and audit log. Use whenever a service must be debuggable in production. Pairs with the audit log shipped by the command bus.
triggers:
  - "logging"
  - "tracing"
  - "metrics"
  - "observability"
---

# observability-stack

## What you get

- `runtime.utils.audit_log` — append-only JSONL audit (already wired into bus).
- Logging convention: `{ts, level, event, actor, task_id, trace_id, ...}`.
- Trace IDs propagated across AAP messages (`trace_id` + `parent_id`).
- RED metrics emitted via `event.emit topic=metrics.red`.

## Production checklist

- [ ] Every command produces an audit record (built-in).
- [ ] Every external call has a trace span.
- [ ] No PII in logs (run `no-pii` rule on `agent_output`).
- [ ] Log retention policy documented in `docs/observability.md`.
- [ ] Dashboards: P50/P95/P99 latency, error rate, saturation.
