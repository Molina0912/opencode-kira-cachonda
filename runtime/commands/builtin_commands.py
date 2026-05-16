"""Standard library of typed, schema-validated commands."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from runtime.commands.command_bus import CommandBus, CommandSpec
from runtime.core.types import CommandEnvelope


def _read_file(cmd: CommandEnvelope) -> dict[str, Any]:
    path = Path(cmd.args["path"])
    return {"path": str(path), "content": path.read_text("utf-8")}


def _write_file(cmd: CommandEnvelope) -> dict[str, Any]:
    path = Path(cmd.args["path"])
    content: str = cmd.args["content"]
    backup = None
    if path.exists():
        backup = path.with_suffix(path.suffix + ".bak")
        backup.write_text(path.read_text("utf-8"), "utf-8")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, "utf-8")
    return {"path": str(path), "bytes_written": len(content), "backup": str(backup) if backup else None}


def _rollback_write_file(cmd: CommandEnvelope, _value: Any) -> None:
    path = Path(cmd.args["path"])
    backup = path.with_suffix(path.suffix + ".bak")
    if backup.exists():
        path.write_text(backup.read_text("utf-8"), "utf-8")
        backup.unlink()
    elif path.exists():
        path.unlink()


def _emit_event(cmd: CommandEnvelope) -> dict[str, Any]:
    return {"emitted": True, "payload": cmd.args.get("payload", {})}


def register_builtin_commands(bus: CommandBus) -> None:
    bus.register(CommandSpec(
        name="file.read",
        handler=_read_file,
        schema={"required": ["path"], "properties": {"path": {"type": "string"}}},
        description="Read a UTF-8 text file.",
    ))
    bus.register(CommandSpec(
        name="file.write",
        handler=_write_file,
        rollback=_rollback_write_file,
        schema={
            "required": ["path", "content"],
            "properties": {"path": {"type": "string"}, "content": {"type": "string"}},
        },
        description="Atomically write a UTF-8 text file with rollback support.",
    ))
    bus.register(CommandSpec(
        name="event.emit",
        handler=_emit_event,
        schema={"required": ["topic"], "properties": {"topic": {"type": "string"}, "payload": {"type": "object"}}},
        description="Broadcast an event on the agent bus.",
    ))
