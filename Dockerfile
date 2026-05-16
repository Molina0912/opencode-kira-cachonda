# syntax=docker/dockerfile:1.7
# Multi-stage, distroless, non-root.

FROM python:3.12-slim AS builder
WORKDIR /build
COPY pyproject.toml ./
COPY runtime/ runtime/
COPY scripts/ scripts/
RUN pip install --no-cache-dir --upgrade pip build && \
    python -m build --wheel --outdir /dist .

FROM gcr.io/distroless/python3-debian12:nonroot AS runtime
WORKDIR /app
COPY --from=builder /dist/*.whl /tmp/
COPY --from=builder /build/runtime /app/runtime
COPY --from=builder /build/scripts /app/scripts
COPY rules/ /app/rules/
COPY agents/ /app/agents/
COPY skills/ /app/skills/
COPY opencode.json AGENTS.md PERSISTENCE-CORE.md /app/
USER nonroot
ENV PYTHONPATH=/app
ENTRYPOINT ["python", "/app/scripts/adadas"]
CMD ["status"]
