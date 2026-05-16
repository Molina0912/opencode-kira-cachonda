# Architecture

## Goals

- **Fully autonomous** — a user goal yields a validated, production-grade deliverable
  with no manual hops.
- **Zero hidden state** — every action is a typed command, every command is audited.
- **Hierarchical governance** — rules enforce safety before agents act, not after.
- **Modular skills** — capabilities snap in and out without touching the kernel.

## Three layers

### 1. Agent layer (`agents/`)

Markdown specs read by [OpenCode](https://opencode.ai). The orchestrator
roster is fixed (14 agents); their behavior is defined in the front-matter
+ body of each `.md`. The runtime layer below is what makes their
declarations executable.

### 2. Runtime layer (`runtime/`)

Pure Python, zero third-party runtime dependencies. Wired through
`runtime.core.bootstrap.boot()` which returns a `Kernel` holding:

- `agents`: `AgentRegistry`
- `skills`: `SkillRegistry`
- `bus`: `CommandBus`
- `rules`: `RuleEngine`

### 3. Governance layer (`rules/`)

JSON manifests + Python predicates. Manifest = metadata (id, severity,
priority, scope). Predicate = the actual check (`runtime.governance.predicates`).
The split lets you ship rules without changing code, and predicates without
changing manifests.

## Request lifecycle

```
user goal
    │
    ▼
master-orchestrator (agents/orchestrators)
    │
    │ 1. consult task-decomposer       → DAG
    │ 2. validate DAG (scheduler.py)
    │ 3. topological_waves(DAG)
    │
    ▼
for each wave (in parallel ≤ max_parallel):
    for each task:
        ▼
        specialist (agents/specialists)
            │
            │ all I/O goes through the bus
            ▼
        CommandBus.execute(envelope)
            │ 1. validate args vs schema
            │ 2. RuleEngine.check_all(scope, ctx)
            │ 3. run handler
            │ 4. audit_log.write(...)
            │ 5. on fail: rollback if registered
            ▼
        TaskResult ──► orchestrator
    │
    ▼
regression-validator (final gate)
    │
    ▼
DELIVERY ENVELOPE
```

## Why no LLM in the safety layer

The rule engine is **deterministic**. It is a pure-Python predicate matcher.
This eliminates the most common production failure mode of agentic systems:
an LLM rationalizing past a safety constraint. The orchestrator may
*propose* anything; only the engine decides what **executes**.

See `docs/governance.md` for the threat model and policy reference.
