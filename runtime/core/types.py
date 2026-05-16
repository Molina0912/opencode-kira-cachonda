"""Shared typed dataclasses. ≤ 150 lines, no business logic."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Any
from uuid import uuid4


class Verdict(str, Enum):
    PASS = "PASS"
    FAIL = "FAIL"
    CONDITIONAL = "CONDITIONAL"


class AAPKind(str, Enum):
    REQUEST = "request"
    RESPONSE = "response"
    EVENT = "event"
    ERROR = "error"
    HEARTBEAT = "heartbeat"


@dataclass(frozen=True)
class AgentRef:
    name: str
    role: str  # orchestrator|specialist|reviewer
    version: str = "1.0.0"


@dataclass(frozen=True)
class CommandEnvelope:
    name: str
    actor: str
    args: dict[str, Any]
    id: str = field(default_factory=lambda: str(uuid4()))
    issued_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    constraints: tuple[str, ...] = ()
    trace_id: str | None = None
    parent_command_id: str | None = None
    rollback_token: str | None = None


@dataclass(frozen=True)
class CommandResult:
    command_id: str
    ok: bool
    value: Any = None
    error: str | None = None
    rolled_back: bool = False
    duration_ms: int = 0


@dataclass(frozen=True)
class Task:
    id: str
    title: str
    specialist: str
    inputs: dict[str, Any]
    acceptance_criteria: tuple[str, ...]
    budget_steps: int = 30
    budget_wall_seconds: int = 300
    depends_on: tuple[str, ...] = ()
    skills_required: tuple[str, ...] = ()
    expected_outputs: tuple[str, ...] = ()
    constraints: tuple[str, ...] = ()


@dataclass(frozen=True)
class TaskResult:
    task_id: str
    verdict: Verdict
    outputs: dict[str, Any] = field(default_factory=dict)
    diff: str | None = None
    logs_uri: str | None = None
    duration_ms: int = 0
    cost_steps: int = 0


@dataclass(frozen=True)
class AAPMessage:
    """Autonomous Agent Protocol v1.0 — wire envelope."""

    sender: AgentRef
    recipient: str  # name or "broadcast"
    kind: AAPKind
    task_id: str
    payload: dict[str, Any]
    id: str = field(default_factory=lambda: str(uuid4()))
    sent_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    trace_id: str | None = None
    parent_id: str | None = None
    constraints: tuple[str, ...] = ()
