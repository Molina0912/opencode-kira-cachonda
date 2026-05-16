"""Hierarchical rule engine. Evaluates rules in priority order and yields verdicts."""

from __future__ import annotations

from collections.abc import Callable, Iterable
from dataclasses import dataclass, field
from importlib import import_module
from typing import Any

from runtime.core.errors import GovernanceViolation

Predicate = Callable[[dict[str, Any]], "RuleOutcome"]


@dataclass(frozen=True)
class Rule:
    id: str
    title: str
    category: str       # critical|high|medium|low
    severity: str       # block|warn|info
    priority: int
    applies_to: tuple[str, ...]
    predicate_ref: str  # "module:function"
    remediation: str = ""
    exceptions: tuple[dict[str, Any], ...] = ()


@dataclass(frozen=True)
class RuleOutcome:
    passed: bool
    detail: str = ""


@dataclass
class EvalReport:
    violations: list[tuple[Rule, RuleOutcome]] = field(default_factory=list)
    warnings: list[tuple[Rule, RuleOutcome]] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return not self.violations


class RuleEngine:
    """Priority-ordered, scope-filtered evaluator."""

    def __init__(self) -> None:
        self._rules: list[Rule] = []
        self._predicates: dict[str, Predicate] = {}

    def register(self, rule: Rule) -> None:
        if any(r.id == rule.id for r in self._rules):
            raise ValueError(f"rule {rule.id} already registered")
        self._rules.append(rule)
        self._rules.sort(key=lambda r: (-r.priority, r.id))

    def evaluate(self, scope: str, context: dict[str, Any]) -> EvalReport:
        report = EvalReport()
        for rule in self._rules:
            if scope not in rule.applies_to:
                continue
            predicate = self._resolve(rule.predicate_ref)
            outcome = predicate(context)
            if outcome.passed:
                continue
            if rule.severity == "block":
                report.violations.append((rule, outcome))
            else:
                report.warnings.append((rule, outcome))
        return report

    def check_all(self, scope: str, context: dict[str, Any]) -> None:
        report = self.evaluate(scope, context)
        if not report.ok:
            first_rule, first_outcome = report.violations[0]
            raise GovernanceViolation(first_rule.id, first_outcome.detail or first_rule.title)

    def rules(self) -> Iterable[Rule]:
        return tuple(self._rules)

    def _resolve(self, ref: str) -> Predicate:
        if ref in self._predicates:
            return self._predicates[ref]
        module_name, _, func_name = ref.partition(":")
        if not module_name or not func_name:
            raise ValueError(f"bad predicate ref: {ref}")
        module = import_module(module_name)
        predicate: Predicate = getattr(module, func_name)
        self._predicates[ref] = predicate
        return predicate
