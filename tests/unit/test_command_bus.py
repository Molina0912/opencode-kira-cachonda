"""Unit tests for the command bus."""

from __future__ import annotations

from pathlib import Path

import pytest

from runtime.commands.builtin_commands import register_builtin_commands
from runtime.commands.command_bus import CommandBus, CommandSpec
from runtime.core.types import CommandEnvelope
from runtime.governance.rule_engine import RuleEngine
from runtime.utils.audit_log import AuditLog


def _bus(tmp_path: Path) -> CommandBus:
    audit = AuditLog(tmp_path / "audit.jsonl")
    bus = CommandBus(rule_engine=RuleEngine(), audit=audit)
    register_builtin_commands(bus)
    return bus


def test_unknown_command_fails(tmp_path: Path) -> None:
    bus = _bus(tmp_path)
    result = bus.execute(CommandEnvelope(name="nope.never", actor="t", args={}))
    assert not result.ok
    assert "unknown" in (result.error or "")


def test_schema_validation_missing_arg(tmp_path: Path) -> None:
    bus = _bus(tmp_path)
    result = bus.execute(CommandEnvelope(name="file.write", actor="t", args={"path": "x"}))
    assert not result.ok
    assert "content" in (result.error or "")


def test_file_write_and_rollback(tmp_path: Path) -> None:
    bus = _bus(tmp_path)
    target = tmp_path / "hello.txt"
    res = bus.execute(CommandEnvelope(
        name="file.write", actor="t",
        args={"path": str(target), "content": "hi"},
    ))
    assert res.ok
    assert target.read_text("utf-8") == "hi"


def test_file_write_creates_backup(tmp_path: Path) -> None:
    bus = _bus(tmp_path)
    target = tmp_path / "f.txt"
    target.write_text("v1", "utf-8")
    res = bus.execute(CommandEnvelope(
        name="file.write", actor="t",
        args={"path": str(target), "content": "v2"},
    ))
    assert res.ok
    assert target.read_text("utf-8") == "v2"
    assert (tmp_path / "f.txt.bak").read_text("utf-8") == "v1"


def test_duplicate_register_fails(tmp_path: Path) -> None:
    bus = _bus(tmp_path)
    with pytest.raises(ValueError):
        bus.register(CommandSpec(name="file.read", handler=lambda c: None, schema={}))


def test_list_commands(tmp_path: Path) -> None:
    bus = _bus(tmp_path)
    names = bus.list_commands()
    assert "file.read" in names
    assert "file.write" in names
    assert "event.emit" in names
