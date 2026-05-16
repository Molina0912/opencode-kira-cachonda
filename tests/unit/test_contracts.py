"""Unit tests for contracts utility."""

from __future__ import annotations

import pytest

from runtime.utils.contracts import ContractError, ensure, require


def test_require_pass() -> None:
    @require(lambda x: x > 0)
    def f(x: int) -> int:
        return x

    assert f(3) == 3


def test_require_fail() -> None:
    @require(lambda x: x > 0)
    def f(x: int) -> int:
        return x

    with pytest.raises(ContractError):
        f(-1)


def test_ensure_pass() -> None:
    @ensure(lambda r: r >= 0)
    def f(x: int) -> int:
        return abs(x)

    assert f(-3) == 3


def test_ensure_fail() -> None:
    @ensure(lambda r: r > 100)
    def f() -> int:
        return 1

    with pytest.raises(ContractError):
        f()
