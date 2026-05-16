"""Typed exception hierarchy. Never raise bare Exception."""

from __future__ import annotations


class AdadasError(Exception):
    """Root of all adadas runtime errors."""

    code: str = "adadas.error"


class SchemaValidationError(AdadasError):
    code = "adadas.schema_invalid"


class GovernanceViolation(AdadasError):
    code = "adadas.governance_violation"

    def __init__(self, rule_id: str, message: str) -> None:
        super().__init__(f"[{rule_id}] {message}")
        self.rule_id = rule_id


class BudgetExceededError(AdadasError):
    code = "adadas.budget_exceeded"


class AgentNotFoundError(AdadasError):
    code = "adadas.agent_not_found"


class CommandRejectedError(AdadasError):
    code = "adadas.command_rejected"


class RollbackFailedError(AdadasError):
    code = "adadas.rollback_failed"


class ProtocolError(AdadasError):
    code = "adadas.protocol_error"
