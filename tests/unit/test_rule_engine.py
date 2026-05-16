"""Unit tests for the rule engine."""

from __future__ import annotations

import pytest

from runtime.core.errors import GovernanceViolation
from runtime.governance.rule_engine import Rule, RuleEngine, RuleOutcome


def always_pass(_ctx: dict) -> RuleOutcome:
    """Public predicate for the engine to reference by name."""
    return RuleOutcome(True)


def always_fail(_ctx: dict) -> RuleOutcome:
    """Public predicate for the engine to reference by name."""
    return RuleOutcome(False, "nope")


def _mk_rule(rid: str, predicate: str, severity: str = "block", priority: int = 100) -> Rule:
    return Rule(
        id=rid, title=rid, category="critical",
        severity=severity, priority=priority,
        applies_to=("command",),
        predicate_ref=f"tests.unit.test_rule_engine:{predicate}",
    )


def test_register_and_evaluate_passing_rule() -> None:
    engine = RuleEngine()
    engine.register(_mk_rule("ok", "always_pass"))
    report = engine.evaluate("command", {})
    assert report.ok
    assert report.violations == []


def test_blocking_rule_raises() -> None:
    engine = RuleEngine()
    engine.register(_mk_rule("bad", "always_fail"))
    with pytest.raises(GovernanceViolation) as exc:
        engine.check_all("command", {})
    assert "bad" in str(exc.value)


def test_priority_order() -> None:
    engine = RuleEngine()
    engine.register(_mk_rule("low", "always_fail", priority=10))
    engine.register(_mk_rule("hi",  "always_fail", priority=900))
    report = engine.evaluate("command", {})
    assert report.violations[0][0].id == "hi"


def test_scope_filter() -> None:
    engine = RuleEngine()
    engine.register(_mk_rule("scoped", "always_fail"))
    report = engine.evaluate("file_write", {})
    assert report.ok


def test_duplicate_registration_rejected() -> None:
    engine = RuleEngine()
    engine.register(_mk_rule("dup", "always_pass"))
    with pytest.raises(ValueError):
        engine.register(_mk_rule("dup", "always_pass"))


def test_warn_severity_does_not_block() -> None:
    engine = RuleEngine()
    engine.register(_mk_rule("soft", "always_fail", severity="warn"))
    report = engine.evaluate("command", {})
    assert report.ok
    assert len(report.warnings) == 1
