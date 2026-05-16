# adadas v2 — Autonomous Open-Source AI Agent System

> A production-grade, fully autonomous, multi-agent AI system built on top of
> the original [`Molina0912/adadas`](https://github.com/Molina0912/adadas)
> OpenCode configuration. v2 adds a hierarchical orchestrator, a typed
> command bus, a priority-ordered rule engine, and a modular skill library —
> wired together by a Python runtime with 48 tests at 91 % coverage.

[![tests](https://img.shields.io/badge/tests-48%2F48-success)](#testing)
[![coverage](https://img.shields.io/badge/coverage-91%25-brightgreen)](#testing)
[![protocol](https://img.shields.io/badge/protocol-AAP%2F1.0-blue)](runtime/agents/aap_protocol.py)
[![license](https://img.shields.io/badge/license-MIT-lightgrey)](LICENSE)

---

## Why this exists

The v1 project was a thoughtful collection of Markdown rules and skills
consumed by the [OpenCode](https://opencode.ai) CLI. v2 keeps every line
of that v1 contribution and **adds an executable runtime** so the rules,
agents, and skills can actually be enforced and orchestrated — not just
read by a model.

## What is new in v2

| layer                 | v1                    | v2                                                                            |
| --------------------- | --------------------- | ----------------------------------------------------------------------------- |
| agents                | 1 (zero-errors-agent) | **14**: 2 orchestrators + 10 specialists + 2 reviewers                        |
| inter-agent protocol  | none                  | **AAP/1.0** — typed envelopes, tracing, governance                             |
| commands              | Markdown only         | **Typed bus** with schema validation, audit log, and automatic rollback        |
| rules                 | Markdown only         | **Hierarchical engine** — priority-ordered JSON manifests + pure predicates    |
| skills                | 18 Markdown skills    | 18 originals + **9 new** runtime-backed skills                                 |
| runtime               | none                  | **Python kernel** (`runtime/`), CLI (`scripts/adadas`), 48 tests, 91 % coverage|

## Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                      USER GOAL                                  │
└───────────────────────────┬─────────────────────────────────────┘
                            ▼
              ┌────────────────────────────┐
              │   master-orchestrator      │
              │  (agents/orchestrators/*)  │
              └─────┬──────────────────────┘
                    │ decomposes via
                    ▼
              ┌────────────────────────────┐
              │   task-decomposer  → DAG   │
              └─────┬──────────────────────┘
                    │ schedules via
                    ▼
   ┌────────────────────────────────────────────────────────┐
   │     scheduler.topological_waves (≤ N parallel)         │
   └────────────┬───────────────────────────────────────────┘
                │  ┌──────────┐  ┌──────────┐  ┌──────────┐
                ├─►│ code-gen │  │ research │  │  static  │
                │  └────┬─────┘  └────┬─────┘  └────┬─────┘
                │       └────────────┬───────────────┘
                │                    │ every action through
                ▼                    ▼
   ┌──────────────────────┐  ┌──────────────────────────┐
   │   command_bus        │  │   rule_engine             │
   │  (typed, governed)   │  │  (priority-ordered)       │
   └──────────┬───────────┘  └────────────┬──────────────┘
              │                           │
              └──────────────┬────────────┘
                             ▼
                     ┌──────────────┐
                     │  audit_log   │  ── JSONL, append-only
                     └──────┬───────┘
                            ▼
              ┌────────────────────────────┐
              │  regression-validator      │  ── final gate
              └────────────────────────────┘
                            │
                            ▼
                  DELIVERY ENVELOPE
```

## Repository layout

```
adadas/
├── agents/                  # markdown specs consumed by OpenCode
│   ├── orchestrators/       # master-orchestrator, task-decomposer
│   ├── specialists/         # code-gen, research, devops, docs, security, ...
│   └── reviewers/           # regression-validator, arbiter
├── commands/                # slash-commands for the CLI
│   ├── orchestration/       # orchestrate, spawn-subagent
│   ├── execution/           # dispatch-command, rollback-last
│   └── governance/          # audit-policy, grant-exception
├── rules/                   # hierarchical governance
│   ├── critical/*.rule.json # block-severity, priority ≥ 900
│   ├── high/*.rule.json     # block / warn, priority ≥ 700
│   └── *.md                 # human-readable companions (v1, preserved)
├── runtime/                 # ⚡ NEW — the actual engine
│   ├── core/                # types, errors, bootstrap
│   ├── agents/              # registry, AAP protocol, scheduler, resource tracker
│   ├── commands/            # typed command bus + built-ins
│   ├── governance/          # rule engine + predicates + exceptions
│   ├── skills/              # skill discovery & registry
│   ├── schemas/             # JSON-Schema for tasks, DAG, commands, rules
│   └── utils/               # config, audit log, contracts, secrets
├── skills/                  # 18 v1 skills + 9 new runtime-backed skills
├── scripts/adadas           # CLI: status, run, lint
├── tests/                   # unit + integration + e2e, 48 tests
├── docs/                    # architecture, ADRs, runbooks
├── Dockerfile               # multi-stage, distroless, non-root
├── pyproject.toml           # pinned deps, ruff, mypy, pytest config
├── Makefile                 # one-command tasks
└── .github/workflows/ci.yml # lint + typecheck + tests + coverage gate
```

## Quick start

```bash
git clone https://github.com/Molina0912/adadas.git
cd adadas
python3 -m venv .venv && source .venv/bin/activate
pip install -e .[dev]

# Inspect what the kernel sees
./scripts/adadas status

# Execute a typed, governed command
./scripts/adadas run file.write --actor docs-writer \
  --args '{"path": "/tmp/hello.md", "content": "# hi"}'

# Lint a file against the rule engine
./scripts/adadas lint runtime/core/types.py

# Run the full test pyramid
make test
```

## Using inside OpenCode

`opencode.json` is shipped with every agent, rule, and skill path
pre-wired. After cloning, place this directory at
`~/.config/opencode/` and restart OpenCode. The default agent is now
`master-orchestrator`.

## Testing

```bash
make test           # unit + integration + e2e
make coverage       # generate htmlcov/index.html
make lint           # ruff + mypy --strict
make verify         # everything above, in one go
```

Gates:

- unit + integration + e2e: **48/48 passing**
- coverage: **≥ 80 %** (currently 91 %)
- ruff / mypy: **0 errors**

## Governance model

Every state-mutating action is funnelled through the **command bus**.
The bus calls the **rule engine** which evaluates rules in
priority order, filtered by scope. A blocking violation raises
`GovernanceViolation` and the rollback (when registered) restores
prior state. The whole flow is written to `runtime/logs/audit.jsonl`.

See [`docs/architecture.md`](docs/architecture.md) and
[`docs/governance.md`](docs/governance.md) for details.

## Deployment (one-click)

```bash
docker build -t adadas:2.0.0 .
docker run --rm -it adadas:2.0.0 status
```

## License

MIT — see [`LICENSE`](LICENSE).

## Acknowledgements

v2 is built on top of [`Molina0912/adadas`](https://github.com/Molina0912/adadas).
All v1 rules, skills, agents, themes, and configuration are preserved unchanged.
