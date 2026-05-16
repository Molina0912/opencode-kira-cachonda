---
description: Dispatch a typed command through the governed bus.
agent: master-orchestrator
---

Build a `CommandEnvelope` and submit it to `runtime.commands.command_bus`.

The bus will:

1. Validate args against the command's JSON-Schema fragment.
2. Run all rules with scope = `command` via the rule engine.
3. Execute the handler.
4. On failure, attempt the registered rollback.
5. Append an audit record.

Use this for ANY state-mutating action. Never call handlers directly.
