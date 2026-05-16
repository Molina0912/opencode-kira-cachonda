# Governance Model

## Principles

1. **Deterministic safety**: no LLM in the rule path.
2. **Priority-ordered**: critical rules evaluated first; first blocking
   violation short-circuits.
3. **Scope-filtered**: rules declare *where* they apply (`command`,
   `file_write`, `shell_exec`, `network`, `agent_output`).
4. **Time-bounded exceptions**: waivers require a date and approver.

## Decision matrix

| severity | engine action                                     |
| -------- | -------------------------------------------------- |
| `block`  | raise `GovernanceViolation`, abort caller          |
| `warn`   | record in `EvalReport.warnings`, caller may proceed |
| `info`   | no-op                                              |

## Rule manifest schema

`runtime/schemas/rule.schema.json` — manifests live in `rules/<level>/*.rule.json`.

```jsonc
{
  "id": "no-secrets",
  "title": "Block hardcoded secrets",
  "category": "critical",
  "severity": "block",
  "priority": 990,
  "applies_to": ["file_write", "file_edit"],
  "predicate": "runtime.governance.predicates:no_hardcoded_secrets",
  "remediation": "Move the secret to env / secret manager.",
  "exceptions": []
}
```

## Active rules (v2.0.0)

| id                       | category | severity | priority | scope                    |
| ------------------------ | -------- | -------- | -------- | ------------------------ |
| zero-errors              | critical | block    | 1000     | file_write / file_edit   |
| no-secrets               | critical | block    | 990      | file_write / file_edit   |
| forbidden-filenames      | critical | block    | 980      | file_write               |
| shell-no-destructive     | critical | block    | 970      | shell_exec               |
| import-budget            | high     | block    | 800      | file_write / file_edit   |
| network-allowlist        | high     | warn     | 700      | network                  |

## Threat model

The engine defends against these failure modes documented in
production agent literature (see `docs/adr/0001-multi-agent-architecture.md`):

- **Confused-deputy writes**: agent A asks agent B to write a file with
  secrets. The bus enforces the rule regardless of caller.
- **Shell escalation**: a model emits `rm -rf /` in a tool call. Blocked
  by `shell-no-destructive` at scope `shell_exec` before the handler
  ever runs.
- **Network exfil**: an agent fetches a non-allowlisted URL. The
  `network-allowlist` rule warns and audits.
- **Spaghetti code drift**: file > 150 lines or generic-named (`utils.py`)
  blocked at write time.
- **Budget runaway**: per-task step + wall-time budget enforced by
  `ResourceTracker`.

## Adding a rule

1. Write the predicate in `runtime/governance/predicates.py`:
   ```python
   def my_rule(ctx: dict) -> RuleOutcome:
       return RuleOutcome(passed=..., detail=...)
   ```
2. Add `rules/<level>/my-rule.rule.json` matching the schema.
3. Add unit tests in `tests/unit/test_predicates.py` and
   `tests/unit/test_rule_engine.py`.
4. Reboot the kernel (`./scripts/adadas status` will list it).
