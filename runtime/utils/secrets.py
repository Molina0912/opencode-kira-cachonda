"""Tiny secrets helper — reads from env / .env, never logs values."""

from __future__ import annotations

import os
from pathlib import Path


class SecretMissingError(RuntimeError):
    pass


def get_secret(name: str, default: str | None = None) -> str:
    value = os.environ.get(name)
    if value is None:
        value = _read_dotenv().get(name, default)
    if value is None:
        raise SecretMissingError(f"secret {name} not configured")
    return value


def _read_dotenv() -> dict[str, str]:
    path = Path(".env")
    if not path.exists():
        return {}
    out: dict[str, str] = {}
    for line in path.read_text("utf-8").splitlines():
        if "=" not in line or line.strip().startswith("#"):
            continue
        k, _, v = line.partition("=")
        out[k.strip()] = v.strip().strip('"').strip("'")
    return out
