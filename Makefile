.PHONY: help install test coverage lint typecheck verify package clean

PY ?= python3

help:
	@echo "make install   - install dev dependencies"
	@echo "make test      - run unit + integration + e2e tests"
	@echo "make coverage  - generate coverage report"
	@echo "make lint      - run ruff"
	@echo "make typecheck - run mypy --strict"
	@echo "make verify    - lint + typecheck + test + coverage"
	@echo "make package   - build the production ZIP archive"
	@echo "make clean     - remove build artifacts"

install:
	$(PY) -m pip install -e .[dev]

test:
	$(PY) -m pytest tests/ -v

coverage:
	$(PY) -m pytest tests/ --cov=runtime --cov-report=term --cov-report=html

lint:
	$(PY) -m ruff check runtime tests scripts

typecheck:
	$(PY) -m mypy runtime

verify: lint typecheck test coverage

package:
	@bash scripts/package.sh

clean:
	rm -rf .pytest_cache htmlcov .coverage dist build *.egg-info
	find . -name '__pycache__' -type d -exec rm -rf {} +
