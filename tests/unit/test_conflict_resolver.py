"""Unit tests for the conflict resolver."""

from __future__ import annotations

import pytest

from runtime.agents.conflict_resolver import Candidate, consensus_strength, resolve


def test_single_candidate_wins() -> None:
    only = Candidate(agent="a", payload={})
    assert resolve([only]) is only


def test_higher_gate_score_wins() -> None:
    a = Candidate(agent="a", payload={"passes_gates": 1.0, "diff_size": 100})
    b = Candidate(agent="b", payload={"passes_gates": 0.0, "diff_size": 10})
    winner = resolve([a, b])
    assert winner.agent == "a"


def test_consensus_strength_identical() -> None:
    a = Candidate(agent="a", payload={"x": 1})
    b = Candidate(agent="b", payload={"x": 1})
    assert consensus_strength([a, b]) == 1.0


def test_resolve_empty_rejected() -> None:
    with pytest.raises(ValueError):
        resolve([])
