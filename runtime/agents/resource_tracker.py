"""Budget & resource tracking per agent / task."""

from __future__ import annotations

from dataclasses import dataclass
from threading import Lock

from runtime.core.errors import BudgetExceededError


@dataclass
class Budget:
    steps: int
    wall_seconds: int


@dataclass
class Usage:
    steps_used: int = 0
    wall_seconds_used: int = 0


class ResourceTracker:
    """Thread-safe budget tracker."""

    def __init__(self) -> None:
        self._budgets: dict[str, Budget] = {}
        self._usage: dict[str, Usage] = {}
        self._lock = Lock()

    def set_budget(self, task_id: str, budget: Budget) -> None:
        with self._lock:
            self._budgets[task_id] = budget
            self._usage.setdefault(task_id, Usage())

    def record(self, task_id: str, steps: int = 0, wall_seconds: int = 0) -> None:
        with self._lock:
            usage = self._usage.setdefault(task_id, Usage())
            usage.steps_used += steps
            usage.wall_seconds_used += wall_seconds
            budget = self._budgets.get(task_id)
            if budget is None:
                return
            if usage.steps_used > budget.steps:
                raise BudgetExceededError(
                    f"task {task_id} exceeded steps budget ({usage.steps_used}/{budget.steps})"
                )
            if usage.wall_seconds_used > budget.wall_seconds:
                raise BudgetExceededError(
                    f"task {task_id} exceeded wall-time budget"
                    f" ({usage.wall_seconds_used}s/{budget.wall_seconds}s)"
                )

    def usage(self, task_id: str) -> Usage:
        with self._lock:
            return self._usage.get(task_id, Usage())
