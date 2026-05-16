---
name: command-runtime
description: Execute typed commands through the governed bus. Provides schema validation, governance enforcement, audit logging, and automatic rollback for failed commands. Use for any file write, shell call, or network action.
triggers:
  - "write a file"
  - "run command"
  - "execute"
---

# command-runtime

A small, type-safe alternative to "just call the function." Every action
flows through the bus → predictable failures, predictable rollbacks.

## Quick start

```python
from runtime.core.bootstrap import boot
from runtime.core.types import CommandEnvelope

kernel = boot()
cmd = CommandEnvelope(
    name="file.write",
    actor="docs-writer",
    args={"path": "out/hello.md", "content": "# Hi"},
)
result = kernel.bus.execute(cmd)
assert result.ok, result.error
```

## Built-in commands

| name        | description                                  | rollback |
| ----------- | -------------------------------------------- | -------- |
| file.read   | Read a UTF-8 file                            | n/a      |
| file.write  | Atomically write a file, keeping a `.bak`    | yes      |
| event.emit  | Broadcast an event to subscribers            | no       |

## Adding a command

1. Implement the handler `(CommandEnvelope) -> Any`.
2. Optionally implement `rollback(CommandEnvelope, value) -> None`.
3. Register via `bus.register(CommandSpec(...))`.
4. Add a JSON-Schema fragment for arg validation.
5. Add a unit test in `tests/unit/test_command_bus.py`.

## Why this exists

Direct function calls bypass governance and have no audit trail. The bus
is the **only** sanctioned way for agents to mutate state.
