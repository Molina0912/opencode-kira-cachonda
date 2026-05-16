---
description: Spawn a single specialist subagent with a typed Task envelope.
agent: master-orchestrator
---

Provision a one-shot specialist for a focused sub-task. Use when the goal
does not warrant a full DAG.

## Inputs

- `specialist`: one of code-generator, research-scout, docs-writer, ...
- `task`: matches `runtime/schemas/task.schema.json`

## Outputs

A `TaskResult` envelope. The orchestrator validates it against the task's
`acceptance_criteria` before reporting back.
