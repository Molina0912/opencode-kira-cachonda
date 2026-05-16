#!/usr/bin/env bash
# Build the production ZIP archive.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

VERSION="$(grep '^version' pyproject.toml | head -1 | sed -E 's/.*"([^"]+)".*/\1/')"
OUT_DIR="$ROOT/dist"
OUT_FILE="$OUT_DIR/adadas-${VERSION}.zip"

mkdir -p "$OUT_DIR"
rm -f "$OUT_FILE"

# Clean ephemeral artifacts before zipping.
find . -type d -name '__pycache__' -prune -exec rm -rf {} +
find . -type d -name '.pytest_cache' -prune -exec rm -rf {} +
find . -type d -name '.ruff_cache' -prune -exec rm -rf {} +
find . -type d -name '.mypy_cache' -prune -exec rm -rf {} +
find . -type d -name 'htmlcov' -prune -exec rm -rf {} +
find . -type d -name '*.egg-info' -prune -exec rm -rf {} +
rm -rf build dist/*.whl dist/*.tar.gz 2>/dev/null || true
rm -f .coverage 2>/dev/null || true
find . -name '*.bak' -delete 2>/dev/null || true
find . -name '*.pyc'  -delete 2>/dev/null || true
find runtime/logs -type f -delete 2>/dev/null || true

zip -r "$OUT_FILE" . \
  -x '.git/*' \
  -x 'dist/*' \
  -x '.venv/*' \
  -x 'venv/*' \
  -x '*.zip' \
  -x '*.log' \
  > /dev/null

echo "Built: $OUT_FILE"
echo "Size:  $(du -h "$OUT_FILE" | cut -f1)"
