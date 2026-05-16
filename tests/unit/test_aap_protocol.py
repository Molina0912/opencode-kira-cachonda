"""Unit tests for the AAP/1.0 protocol codec."""

from __future__ import annotations

import pytest

from runtime.agents.aap_protocol import PROTOCOL_VERSION, decode, encode
from runtime.core.errors import ProtocolError
from runtime.core.types import AAPKind, AAPMessage, AgentRef


def _msg() -> AAPMessage:
    return AAPMessage(
        sender=AgentRef("alice", "specialist"),
        recipient="bob",
        kind=AAPKind.REQUEST,
        task_id="T1",
        payload={"hello": "world"},
    )


def test_roundtrip() -> None:
    raw = encode(_msg())
    assert raw["protocol"] == PROTOCOL_VERSION
    back = decode(raw)
    assert back.sender.name == "alice"
    assert back.kind is AAPKind.REQUEST
    assert back.payload == {"hello": "world"}


def test_reject_wrong_protocol() -> None:
    raw = encode(_msg())
    raw["protocol"] = "AAP/2.0"
    with pytest.raises(ProtocolError):
        decode(raw)


def test_reject_missing_field() -> None:
    raw = encode(_msg())
    del raw["task_id"]
    with pytest.raises(ProtocolError):
        decode(raw)
