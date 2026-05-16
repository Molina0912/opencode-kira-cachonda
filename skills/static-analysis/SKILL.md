---
name: static-analysis
description: Multi-language SAST pipeline. Auto-detects stack and runs ruff/mypy/bandit (py), eslint/tsc/semgrep (ts), clippy/cargo-audit (rs), staticcheck/gosec (go). Emits a typed AnalysisReport. Use before merging any code change.
triggers:
  - "static analysis"
  - "lint"
  - "type check"
  - "sast"
---

# static-analysis

## Verdict policy

- Any `critical` or `high` finding → `FAIL`.
- `medium` allowed only with an active rule exception.
- `low` / `info` always permitted.

## Auto-detection

- `pyproject.toml` or `*.py` → Python stack
- `package.json` or `tsconfig.json` → JS/TS stack
- `Cargo.toml` → Rust stack
- `go.mod` → Go stack

## Output

```jsonc
{
  "stack": "python",
  "tools": ["ruff", "mypy", "bandit", "semgrep"],
  "findings": [
    { "tool": "bandit", "severity": "high", "file": "auth.py",
      "line": 42, "rule": "B105", "message": "hardcoded password",
      "remediation": "use env var" }
  ],
  "verdict": "FAIL"
}
```
