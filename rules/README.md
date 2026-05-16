# Rule Catalog

The rule engine evaluates rules in priority order, filtered by scope.

## Levels

| level    | severity policy             | examples                                                   |
| -------- | --------------------------- | ---------------------------------------------------------- |
| critical | always `block`              | zero-errors, no-secrets, shell-no-destructive              |
| high     | mostly `block`, some `warn` | import-budget, network-allowlist, security-hardening       |
| medium   | mostly `warn`               | docs-sync, logging-standards                               |
| low      | always `info`               | response-format, style preferences                         |

## Hierarchy

Rules are loaded by `runtime.governance.rule_loader` from any `*.rule.json`
file under `rules/`. Markdown docs (one per rule) provide the rationale
shared with humans; the JSON manifest is what the engine executes.

## Adding a rule

1. Write the predicate in `runtime/governance/predicates.py` (pure function,
   returns `RuleOutcome`).
2. Create `rules/<level>/<rule-id>.rule.json` matching `runtime/schemas/rule.schema.json`.
3. Optionally write `rules/<level>/<rule-id>.md` for context.
4. Run `pytest tests/unit/test_rule_engine.py` to verify registration.

## Exceptions

Time-bounded exceptions live in `runtime/governance/exceptions.json` and are
managed via `runtime.governance.exceptions_store.ExceptionsStore`.
