---
name: governance-engine
description: Hierarchical, priority-ordered rule evaluation. Block destructive commands, prevent secret leaks, enforce file-size limits, and manage time-bound exceptions. Use whenever an agent proposes a sensitive action.
triggers:
  - "policy"
  - "guardrail"
  - "compliance"
---

# governance-engine

## Concepts

- **Rule**: predicate + metadata (id, severity, priority, scope).
- **Scope**: where the rule applies (`command`, `file_write`, `shell_exec`, ...).
- **Severity**: `block` (raise), `warn` (record), `info` (no-op).
- **Priority**: 0–1000. Higher runs first.
- **Exception**: time-bounded waiver attached to a rule id.

## Decision flow

```
proposed_action ──► RuleEngine.evaluate(scope, ctx) ──► EvalReport
                                                      │
                          ┌───────────────────────────┴──────────────┐
                          ▼                                          ▼
                     no violations                              ≥ 1 violation
                          │                                          │
                          ▼                                          ▼
                       execute                              raise GovernanceViolation
                                                              (rule.id, detail)
```

## Adding a rule (programmatic)

```python
from runtime.governance import Rule, RuleEngine

engine = RuleEngine()
engine.register(Rule(
    id="no-pii",
    title="Block PII in logs",
    category="critical", severity="block", priority=950,
    applies_to=("agent_output",),
    predicate_ref="my_pkg.predicates:no_pii",
))
```

## Exceptions

Use sparingly. Always set a near-term expiry.

```python
from datetime import date
from runtime.governance.exceptions_store import Exception_, ExceptionsStore
ExceptionsStore("runtime/logs/exceptions.json").add(
    Exception_(rule_id="import-budget", reason="legacy module", expires=date(2026, 12, 31))
)
```
