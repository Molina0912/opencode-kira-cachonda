---
name: agent-orchestration
description: Decompose complex goals into DAGs, schedule sub-tasks across specialist subagents with bounded parallelism, and integrate their outputs through the conflict resolver. Use when a task spans multiple domains (code + research + devops) or needs > 3 sub-tasks.
triggers:
  - "complex multi-step"
  - "multi-agent"
  - "orchestrate"
  - "build an entire system"
---

# agent-orchestration

End-to-end orchestration of the adadas multi-agent runtime.

## When to use

- The goal touches ≥ 2 domains (code, devops, docs, security, research).
- The goal requires > 3 atomic actions.
- The goal must be validated by `regression-validator` before delivery.

## How to use (programmatic)

```python
from runtime.core.bootstrap import boot
from runtime.agents.scheduler import DAG, topological_waves
from runtime.core.types import Task

kernel = boot()

tasks = [
    Task(id="T1", title="Generate API", specialist="code-generator",
         inputs={"spec": "openapi.yaml"}, acceptance_criteria=("compiles",)),
    Task(id="T2", title="Tests", specialist="test-architect",
         inputs={}, acceptance_criteria=("coverage>=80",), depends_on=("T1",)),
    Task(id="T3", title="Validate", specialist="regression-validator",
         inputs={}, acceptance_criteria=("all_gates_pass",), depends_on=("T2",)),
]
dag = DAG(goal="ship API", nodes=tuple(tasks), max_parallel=4)
schedule = topological_waves(dag)
```

## Outputs

`Schedule.waves` — list of independent task batches, ready for parallel dispatch.

## Failure modes

- Cycle in dependencies → `ValueError` from `DAG.validate()`.
- Specialist not registered → `AgentNotFoundError`.
- Budget exceeded mid-wave → `BudgetExceededError` (orchestrator replans).

## See also

- `runtime/agents/scheduler.py`
- `runtime/agents/conflict_resolver.py`
- `agents/orchestrators/master-orchestrator.md`
