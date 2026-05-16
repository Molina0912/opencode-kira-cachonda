---
description: Roll back the most recent rollback-capable command.
agent: master-orchestrator
---

Locate the most recent audit record with `event=command.ok` whose command
has a registered rollback, invoke the rollback, and append a
`command.rolled_back` record.

If no rollback-capable command is found, emit a `stop-and-ask` event so the
user can clarify intent.
