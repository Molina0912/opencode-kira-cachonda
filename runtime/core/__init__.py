"""Adadas runtime — core module.

Public entry-points:

- :mod:`runtime.core.bootstrap`   bring the whole system up
- :mod:`runtime.core.types`        shared dataclasses
- :mod:`runtime.core.errors`       typed exception hierarchy
"""

from runtime.core.errors import (
    AdadasError,
    BudgetExceededError,
    GovernanceViolation,
    SchemaValidationError,
)
from runtime.core.types import (
    AAPMessage,
    AgentRef,
    CommandEnvelope,
    CommandResult,
    Task,
    TaskResult,
    Verdict,
)

__all__ = [
    "AAPMessage",
    "AdadasError",
    "AgentRef",
    "BudgetExceededError",
    "CommandEnvelope",
    "CommandResult",
    "GovernanceViolation",
    "SchemaValidationError",
    "Task",
    "TaskResult",
    "Verdict",
]
