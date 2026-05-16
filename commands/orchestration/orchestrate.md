---
description: Orchestrate a complex task end-to-end via master-orchestrator.
agent: master-orchestrator
---

Run the full autonomous pipeline for the given goal.

## Steps

1. Invoke `task-decomposer` to produce a validated DAG (`runtime/schemas/dag.schema.json`).
2. Pass the DAG to `runtime.agents.scheduler.topological_waves`.
3. For each wave, dispatch tasks in parallel (≤ `max_parallel`).
4. Stream progress; on any failure, replan from the failed node.
5. Final wave **must** include `regression-validator` with `verdict=PASS`.
6. Emit the `DELIVERY ENVELOPE` to the user.

## Inputs

- `goal`: free-text user objective
- `constraints` (optional): array of rule IDs to enforce strictly
- `max_parallel` (optional, default 8)

## Outputs

A `DELIVERY ENVELOPE` block plus all generated artifacts on disk.
