"""Unit tests for skill discovery."""

from __future__ import annotations

from pathlib import Path

from runtime.skills.skill_registry import default_skill_registry, discover


def test_discover_finds_skills(repo_root: Path) -> None:
    skills = discover(repo_root / "skills")
    names = {s.name for s in skills}
    assert "agent-orchestration" in names
    assert "governance-engine" in names


def test_registry_search(repo_root: Path) -> None:
    reg = default_skill_registry(repo_root / "skills")
    results = reg.find("orchestration")
    assert any("orchestration" in r.name for r in results)
