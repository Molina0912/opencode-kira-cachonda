"""Unit tests for budget tracking."""

from __future__ import annotations

import pytest

from runtime.agents.resource_tracker import Budget, ResourceTracker
from runtime.core.errors import BudgetExceededError


def test_under_budget_ok() -> None:
    tracker = ResourceTracker()
    tracker.set_budget("T1", Budget(steps=10, wall_seconds=60))
    tracker.record("T1", steps=5)
    assert tracker.usage("T1").steps_used == 5


def test_step_budget_exceeded() -> None:
    tracker = ResourceTracker()
    tracker.set_budget("T1", Budget(steps=5, wall_seconds=60))
    with pytest.raises(BudgetExceededError):
        tracker.record("T1", steps=6)


def test_wall_budget_exceeded() -> None:
    tracker = ResourceTracker()
    tracker.set_budget("T1", Budget(steps=100, wall_seconds=10))
    with pytest.raises(BudgetExceededError):
        tracker.record("T1", wall_seconds=11)
