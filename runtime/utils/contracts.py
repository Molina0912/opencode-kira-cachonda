"""Lightweight pre/post-condition decorator. No third-party deps."""

from __future__ import annotations

from collections.abc import Callable
from functools import wraps
from typing import Any, TypeVar

F = TypeVar("F", bound=Callable[..., Any])


class ContractError(AssertionError):
    pass


def require(predicate: Callable[..., bool], message: str = "precondition failed") -> Callable[[F], F]:
    def decorator(func: F) -> F:
        @wraps(func)
        def inner(*args: Any, **kwargs: Any) -> Any:
            if not predicate(*args, **kwargs):
                raise ContractError(f"{func.__name__}: {message}")
            return func(*args, **kwargs)
        return inner  # type: ignore[return-value]
    return decorator


def ensure(predicate: Callable[[Any], bool], message: str = "postcondition failed") -> Callable[[F], F]:
    def decorator(func: F) -> F:
        @wraps(func)
        def inner(*args: Any, **kwargs: Any) -> Any:
            result = func(*args, **kwargs)
            if not predicate(result):
                raise ContractError(f"{func.__name__}: {message}")
            return result
        return inner  # type: ignore[return-value]
    return decorator
