"""Unit tests for the DAG scheduler."""

from __future__ import annotations

import pytest

from runtime.agents.scheduler import DAG, topological_waves
from runtime.core.types import Task


def _t(tid: str, deps: tuple[str, ...] = ()) -> Task:
    return Task(
        id=tid, title=tid, specialist="code-generator",
        inputs={}, acceptance_criteria=("done",),
        depends_on=deps,
    )


def test_linear_chain() -> None:
    dag = DAG(goal="x", nodes=(_t("T1"), _t("T2", ("T1",)), _t("T3", ("T2",))))
    schedule = topological_waves(dag)
    assert [w[0].id for w in schedule.waves] == ["T1", "T2", "T3"]


def test_parallel_wave() -> None:
    dag = DAG(goal="x", nodes=(_t("T1"), _t("T2"), _t("T3", ("T1", "T2"))), max_parallel=8)
    schedule = topological_waves(dag)
    assert sorted(t.id for t in schedule.waves[0]) == ["T1", "T2"]
    assert schedule.waves[1][0].id == "T3"


def test_cycle_rejected() -> None:
    dag = DAG(goal="x", nodes=(_t("T1", ("T2",)), _t("T2", ("T1",))))
    with pytest.raises(ValueError):
        topological_waves(dag)


def test_unknown_dependency_rejected() -> None:
    dag = DAG(goal="x", nodes=(_t("T1", ("Tnope",)),))
    with pytest.raises(ValueError):
        topological_waves(dag)


def test_max_parallel_caps_wave_size() -> None:
    nodes = tuple(_t(f"T{i}") for i in range(6))
    dag = DAG(goal="x", nodes=nodes, max_parallel=2)
    schedule = topological_waves(dag)
    assert all(len(w) <= 2 for w in schedule.waves)
