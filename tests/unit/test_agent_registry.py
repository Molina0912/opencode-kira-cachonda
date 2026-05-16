"""Unit tests for the agent registry."""

from __future__ import annotations

import pytest

from runtime.agents.agent_registry import AgentRegistry, AgentSpec, default_registry
from runtime.core.errors import AgentNotFoundError
from runtime.core.types import AgentRef


def test_default_registry_has_canonical_agents() -> None:
    reg = default_registry()
    names = {a.ref.name for a in reg.all()}
    assert {"master-orchestrator", "code-generator", "regression-validator"} <= names


def test_get_missing_raises() -> None:
    reg = AgentRegistry()
    with pytest.raises(AgentNotFoundError):
        reg.get("ghost")


def test_find_best_match_prefers_skill_overlap() -> None:
    reg = AgentRegistry()
    reg.register(AgentSpec(AgentRef("a", "specialist"), "", frozenset({"python"}), frozenset({"code"})))
    reg.register(AgentSpec(AgentRef("b", "specialist"), "", frozenset({"python", "fastapi"}), frozenset({"code"})))
    best = reg.find_best_match("code", frozenset({"python", "fastapi"}))
    assert best.ref.name == "b"


def test_duplicate_register_rejected() -> None:
    reg = AgentRegistry()
    spec = AgentSpec(AgentRef("a", "specialist"), "")
    reg.register(spec)
    with pytest.raises(ValueError):
        reg.register(spec)
