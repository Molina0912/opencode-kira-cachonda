# ADR 0001 — Multi-agent architecture with deterministic governance

- **Status**: Accepted
- **Date**: 2026-05-15
- **Deciders**: adadas v2 contributors

## Context

v1 of adadas shipped a single primary agent (`zero-errors-agent`) and a
collection of Markdown rules + skills consumed by the OpenCode CLI. The
configuration was excellent as *guidance* for a model, but it had no
*enforcement*: nothing prevented an agent from violating a rule beyond
the model's own discipline.

Production AI-agent research published through 2025–2026 (Galileo, Palo
Alto Networks, COA-MAS, OneTrust, Reddit `r/AI_Agents` engineering
discussions) converges on three architectural conclusions:

1. Multi-agent decomposition outperforms monolithic agents on complex
   tasks, but only when there is an explicit **orchestrator + scheduler**.
2. Safety layers must be **deterministic** — never delegate the "is this
   action allowed?" decision to an LLM.
3. Every action must be **typed, audited, and rollback-aware**.

## Decision

Adopt the three-layer architecture described in `docs/architecture.md`:

- **Agent layer** — 14 specialized agents (orchestrators, specialists,
  reviewers), Markdown specs.
- **Runtime layer** — Python kernel with typed command bus, agent
  registry, scheduler, conflict resolver, resource tracker.
- **Governance layer** — priority-ordered rule engine with scoped
  predicates and time-bounded exceptions.

The orchestrator may *propose* anything; only the rule engine + command
bus decide what executes.

## Consequences

### Positive

- A blocking violation short-circuits before any I/O.
- The full execution history is recoverable from `runtime/logs/audit.jsonl`.
- New rules ship without touching agent code.
- New agents ship without touching the rule engine.
- Tests can drive the whole kernel via `boot()` — 48 tests, 91 % coverage.

### Negative

- Two layers of indirection (bus + engine) add latency. Mitigation:
  predicates are pure Python, < 1 ms typical.
- The orchestrator can deadlock if it requests a privilege not granted
  by any active exception. Mitigation: `stop-and-ask` is wired as a
  fallback.

### Alternatives considered

- **LangGraph / CrewAI / AutoGen as runtime**: rejected for the v2
  scope. Their state machines pre-suppose long-running services; adadas
  v2 targets a CLI / dev-tool footprint with zero runtime deps. The
  built-in kernel is ~ 600 lines.
- **One-shot rule evaluation post-execution**: rejected — "observe after
  the fact" patterns are the documented production failure mode
  (Reddit `r/AI_Agents` 2025 retro; Galileo agent-governance paper).
