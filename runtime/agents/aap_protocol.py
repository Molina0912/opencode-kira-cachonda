"""AAP/1.0 — Autonomous Agent Protocol.

Wire format: JSON over stdio or in-process queues. The protocol layer is
responsible for envelope validation, tracing propagation, and rejection of
malformed messages.
"""

from __future__ import annotations

from dataclasses import asdict
from typing import Any

from runtime.core.errors import ProtocolError
from runtime.core.types import AAPKind, AAPMessage, AgentRef

PROTOCOL_VERSION = "AAP/1.0"


def encode(msg: AAPMessage) -> dict[str, Any]:
    return {
        "protocol": PROTOCOL_VERSION,
        "id": msg.id,
        "from": asdict(msg.sender),
        "to": msg.recipient,
        "kind": msg.kind.value,
        "task_id": msg.task_id,
        "payload": msg.payload,
        "sent_at": msg.sent_at,
        "trace_id": msg.trace_id,
        "parent_id": msg.parent_id,
        "constraints": list(msg.constraints),
    }


def decode(raw: dict[str, Any]) -> AAPMessage:
    if raw.get("protocol") != PROTOCOL_VERSION:
        raise ProtocolError(f"unsupported protocol: {raw.get('protocol')}")
    try:
        sender_raw = raw["from"]
        sender = AgentRef(
            name=sender_raw["name"],
            role=sender_raw["role"],
            version=sender_raw.get("version", "1.0.0"),
        )
        return AAPMessage(
            id=raw["id"],
            sender=sender,
            recipient=raw["to"],
            kind=AAPKind(raw["kind"]),
            task_id=raw["task_id"],
            payload=raw.get("payload", {}),
            sent_at=raw["sent_at"],
            trace_id=raw.get("trace_id"),
            parent_id=raw.get("parent_id"),
            constraints=tuple(raw.get("constraints", ())),
        )
    except KeyError as exc:
        raise ProtocolError(f"missing field: {exc}") from exc
