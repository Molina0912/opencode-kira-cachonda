# Changelog

All notable changes follow [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)
and [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.0.0] — 2026-05-15

### Added — Multi-agent autonomy

- `agents/orchestrators/master-orchestrator.md` — top-level autonomous planner.
- `agents/orchestrators/task-decomposer.md` — pure DAG planner with strict output schema.
- `agents/specialists/code-generator.md` — production code, zero-errors-compliant.
- `agents/specialists/code-integrator.md` — deterministic merge of parallel outputs.
- `agents/specialists/research-scout.md` — autonomous OSINT with anti-hallucination protocol.
- `agents/specialists/formal-verifier.md` — invariants + property-based tests.
- `agents/specialists/static-analyzer.md` — multi-stack SAST runner.
- `agents/specialists/refactor-engineer.md` — semantics-preserving transformations.
- `agents/specialists/devops-builder.md` — CI/CD, containers, IaC, SBOM.
- `agents/specialists/docs-writer.md` — synchronized docs, ADRs.
- `agents/specialists/security-auditor.md` — OWASP + STRIDE + SCA.
- `agents/specialists/test-architect.md` — full test pyramid.
- `agents/reviewers/regression-validator.md` — final delivery gate.
- `agents/reviewers/arbiter-agent.md` — weighted tie-breaker.

### Added — Inter-agent protocol

- AAP/1.0 (`runtime/agents/aap_protocol.py`) — typed envelopes, tracing,
  governance constraints, malformed-message rejection.
- `runtime/agents/scheduler.py` — DAG scheduler with bounded parallelism.
- `runtime/agents/conflict_resolver.py` — deterministic tie-breaking by
  weighted rubric.
- `runtime/agents/resource_tracker.py` — per-task step + wall-time budgets.
- `runtime/agents/agent_registry.py` — capability-scored agent lookup.

### Added — Standardized command execution layer

- `runtime/commands/command_bus.py` — typed, governed, audited, rollback-aware.
- `runtime/commands/builtin_commands.py` — `file.read`, `file.write` (with
  `.bak` rollback), `event.emit`.
- `runtime/schemas/command.schema.json` — wire schema.
- Slash commands: `commands/orchestration/orchestrate.md`,
  `commands/orchestration/spawn-subagent.md`,
  `commands/execution/dispatch-command.md`,
  `commands/execution/rollback-last.md`,
  `commands/governance/audit-policy.md`,
  `commands/governance/grant-exception.md`.

### Added — Granular rule-based governance

- `runtime/governance/rule_engine.py` — priority-ordered, scope-filtered,
  block/warn/info severities.
- `runtime/governance/predicates.py` — pure predicates: secrets, file
  size, forbidden names, destructive shell, network allowlist, imports.
- `runtime/governance/exceptions_store.py` — time-bounded waivers.
- `runtime/governance/rule_loader.py` — discovers `*.rule.json` manifests.
- Rule manifests: `rules/critical/{zero-errors, no-secrets,
  forbidden-filenames, shell-no-destructive}.rule.json`;
  `rules/high/{import-budget, network-allowlist}.rule.json`.
- `runtime/schemas/rule.schema.json`.

### Added — Modular skill library

- `skills/agent-orchestration/SKILL.md` — DAG + scheduler usage.
- `skills/command-runtime/SKILL.md` — typed command bus usage.
- `skills/governance-engine/SKILL.md` — rule engine usage.
- `skills/research-autonomous/SKILL.md` — continuous KB refresh.
- `skills/formal-verification/SKILL.md` — Hypothesis / fast-check / Z3.
- `skills/static-analysis/SKILL.md` — multi-language SAST.
- `skills/code-refactor/SKILL.md` — safe transformations.
- `skills/devops-automation/SKILL.md` — CI/CD, containers, IaC.
- `skills/observability-stack/SKILL.md` — logs, traces, metrics.

### Added — Runtime kernel

- `runtime/core/{bootstrap, types, errors}.py`.
- `runtime/utils/{audit_log, config, contracts, secrets}.py`.
- `runtime/skills/skill_registry.py` — discovery by SKILL.md scan.
- CLI: `scripts/adadas` (status, run, lint).

### Added — Tests & verification

- 48 tests: 36 unit + 9 integration + 2 e2e + 1 boot smoke.
- pytest + coverage; gate ≥ 80 %; currently **91 %**.
- `tests/conftest.py` with shared fixtures.

### Added — Packaging & deployment

- `pyproject.toml` (PEP 621), pinned dev deps.
- `Dockerfile` — multi-stage, distroless, non-root.
- `Makefile` — `test`, `coverage`, `lint`, `verify`, `package`.
- `.github/workflows/ci.yml` — lint + typecheck + tests + coverage gate.
- `.gitignore`, `LICENSE`, `docs/architecture.md`,
  `docs/governance.md`, `docs/adr/0001-multi-agent-architecture.md`.

### Preserved (unchanged from v1)

- 56 Markdown rules under `rules/*.md`
- 18 v1 skills (zero-errors, opencode-mastery, skill-creator, etc.)
- `AGENTS.md`, `PERSISTENCE-CORE.md`, `opencode.json`
- v1 commands under `commands/*.md`
- 3 themes under `themes/`

### Removed

- Nothing. v2 is strictly additive.
