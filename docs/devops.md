# DevOps

## Local development

```bash
make install      # editable install + dev deps
make verify       # lint + typecheck + tests + coverage
./scripts/adadas status
```

## Container

```bash
docker build -t adadas:2.0.0 .
docker run --rm adadas:2.0.0 status
```

The container is **distroless + non-root**. The CLI is the entry-point;
swap the `CMD` to run `lint` or `run`.

## CI

`.github/workflows/ci.yml` runs on every push and PR:

1. Matrix: Python 3.10 / 3.11 / 3.12 / 3.13
2. `ruff check` — must be 0 errors
3. `mypy --strict` — must be 0 errors
4. `pytest --cov-fail-under=80` — 48 tests, ≥ 80 % coverage

All action SHAs are **pinned** (no `@latest` references).

## Release

```bash
make package    # build the production ZIP archive
```

This produces `dist/adadas-2.0.0.zip` with:

- All source (no `__pycache__`, no logs, no caches)
- `README.md`, `CHANGELOG.md`, `LICENSE`
- Test suite + fixtures
- `pyproject.toml`, `Dockerfile`, `Makefile`, `.github/workflows/`
