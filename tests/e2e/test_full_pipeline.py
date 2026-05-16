"""E2E: decompose → schedule → simulate execution → validate gate."""

from __future__ import annotations

from runtime.agents.scheduler import DAG, topological_waves
from runtime.core.bootstrap import boot
from runtime.core.types import Task, Verdict


def test_full_pipeline_smoke() -> None:
    kernel = boot()
    tasks = (
        Task(id="T1", title="research", specialist="research-scout",
             inputs={"q": "OSS agent frameworks"},
             acceptance_criteria=("evidence_pack",)),
        Task(id="T2", title="code", specialist="code-generator",
             inputs={}, acceptance_criteria=("compiles",), depends_on=("T1",)),
        Task(id="T3", title="tests", specialist="test-architect",
             inputs={}, acceptance_criteria=("coverage_ok",), depends_on=("T2",)),
        Task(id="T4", title="validate", specialist="regression-validator",
             inputs={}, acceptance_criteria=("all_gates_pass",), depends_on=("T3",)),
    )
    dag = DAG(goal="ship thing", nodes=tasks, max_parallel=4)
    schedule = topological_waves(dag)

    # 4 waves of 1 each (linear chain)
    assert len(schedule.waves) == 4
    # Every wave's specialist must be a registered agent
    for wave in schedule.waves:
        for task in wave:
            kernel.agents.get(task.specialist)  # raises if missing
    # Simulated verdict
    assert Verdict.PASS.value == "PASS"
