"""Typed, governed command execution bus with rollback + audit log."""

from __future__ import annotations

import time
from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

from runtime.core.errors import (
    CommandRejectedError,
    GovernanceViolation,
    RollbackFailedError,
)
from runtime.core.types import CommandEnvelope, CommandResult
from runtime.governance.rule_engine import RuleEngine
from runtime.utils.audit_log import AuditLog

Handler = Callable[[CommandEnvelope], Any]
Rollback = Callable[[CommandEnvelope, Any], None]


@dataclass
class CommandSpec:
    name: str
    handler: Handler
    schema: dict[str, Any]
    rollback: Rollback | None = None
    description: str = ""


class CommandBus:
    """Validates → governs → executes → audits → optionally rolls back."""

    def __init__(self, rule_engine: RuleEngine, audit: AuditLog | None = None) -> None:
        self._specs: dict[str, CommandSpec] = {}
        self._rules = rule_engine
        self._audit = audit or AuditLog()

    def register(self, spec: CommandSpec) -> None:
        if spec.name in self._specs:
            raise ValueError(f"command {spec.name} already registered")
        self._specs[spec.name] = spec

    def execute(self, cmd: CommandEnvelope) -> CommandResult:
        started = time.perf_counter()
        spec = self._specs.get(cmd.name)
        if spec is None:
            return self._fail(cmd, started, f"unknown command: {cmd.name}")

        try:
            self._validate(spec, cmd)
            self._rules.check_all("command", {"command": cmd.name, "args": cmd.args, "actor": cmd.actor})
        except (CommandRejectedError, GovernanceViolation) as exc:
            return self._fail(cmd, started, str(exc))

        try:
            value = spec.handler(cmd)
        except Exception as exc:
            rolled = self._try_rollback(spec, cmd, None)
            return self._fail(cmd, started, f"handler error: {exc}", rolled_back=rolled)

        duration_ms = int((time.perf_counter() - started) * 1000)
        result = CommandResult(command_id=cmd.id, ok=True, value=value, duration_ms=duration_ms)
        self._audit.write({"event": "command.ok", "cmd": cmd.__dict__, "duration_ms": duration_ms})
        return result

    def _fail(
        self,
        cmd: CommandEnvelope,
        started: float,
        message: str,
        rolled_back: bool = False,
    ) -> CommandResult:
        duration_ms = int((time.perf_counter() - started) * 1000)
        self._audit.write({"event": "command.fail", "cmd": cmd.__dict__, "error": message})
        return CommandResult(
            command_id=cmd.id, ok=False, error=message,
            rolled_back=rolled_back, duration_ms=duration_ms,
        )

    def _try_rollback(self, spec: CommandSpec, cmd: CommandEnvelope, value: Any) -> bool:
        if spec.rollback is None:
            return False
        try:
            spec.rollback(cmd, value)
            self._audit.write({"event": "command.rolled_back", "cmd_id": cmd.id})
            return True
        except Exception as exc:
            raise RollbackFailedError(f"rollback failed for {cmd.id}: {exc}") from exc

    def _validate(self, spec: CommandSpec, cmd: CommandEnvelope) -> None:
        required = set(spec.schema.get("required", ()))
        missing = required - set(cmd.args.keys())
        if missing:
            raise CommandRejectedError(f"missing args for {spec.name}: {sorted(missing)}")
        types = spec.schema.get("properties", {})
        for key, prop in types.items():
            if key not in cmd.args:
                continue
            expected = prop.get("type")
            if expected and not _matches(cmd.args[key], expected):
                raise CommandRejectedError(f"arg {key!r} has wrong type, expected {expected}")

    def list_commands(self) -> list[str]:
        return sorted(self._specs.keys())


_JSON_TYPES = {
    "string": str, "integer": int, "number": (int, float),
    "boolean": bool, "object": dict, "array": list,
}


def _matches(value: Any, expected: str) -> bool:
    target = _JSON_TYPES.get(expected)
    return isinstance(value, target) if target else True
