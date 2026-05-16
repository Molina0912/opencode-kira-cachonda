"""Configuration loader. Reads ``opencode.json`` + env overrides."""

from __future__ import annotations

import json
import os
from dataclasses import dataclass
from pathlib import Path

_REPO_ROOT = Path(__file__).resolve().parents[2]


@dataclass(frozen=True)
class Config:
    repo_root: Path
    rules_dir: Path
    skills_dir: Path
    agents_dir: Path
    logs_dir: Path
    max_parallel_agents: int = 8


def get_config() -> Config:
    rules = Path(os.environ.get("ADADAS_RULES_DIR", _REPO_ROOT / "rules"))
    skills = Path(os.environ.get("ADADAS_SKILLS_DIR", _REPO_ROOT / "skills"))
    agents = Path(os.environ.get("ADADAS_AGENTS_DIR", _REPO_ROOT / "agents"))
    logs = Path(os.environ.get("ADADAS_LOGS_DIR", _REPO_ROOT / "runtime/logs"))
    return Config(
        repo_root=_REPO_ROOT,
        rules_dir=rules,
        skills_dir=skills,
        agents_dir=agents,
        logs_dir=logs,
        max_parallel_agents=int(os.environ.get("ADADAS_MAX_PARALLEL", "8")),
    )


def load_opencode_json() -> dict:
    path = _REPO_ROOT / "opencode.json"
    return json.loads(path.read_text("utf-8")) if path.exists() else {}
