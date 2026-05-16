"""DAG scheduler with bounded parallelism. Pure logic, no I/O."""

from __future__ import annotations

from collections import defaultdict, deque
from collections.abc import Iterable
from dataclasses import dataclass, field

from runtime.core.types import Task


@dataclass
class DAG:
    goal: str
    nodes: tuple[Task, ...]
    max_parallel: int = 8
    rollback_strategy: str = ""

    def validate(self) -> None:
        ids = {n.id for n in self.nodes}
        if len(ids) != len(self.nodes):
            raise ValueError("duplicate task ids")
        for node in self.nodes:
            for dep in node.depends_on:
                if dep not in ids:
                    raise ValueError(f"{node.id} depends on unknown {dep}")
        if _has_cycle(self.nodes):
            raise ValueError("cycle detected")


def _has_cycle(nodes: Iterable[Task]) -> bool:
    graph: dict[str, list[str]] = defaultdict(list)
    indeg: dict[str, int] = defaultdict(int)
    all_ids = []
    for n in nodes:
        all_ids.append(n.id)
        indeg.setdefault(n.id, 0)
        for d in n.depends_on:
            graph[d].append(n.id)
            indeg[n.id] += 1
    queue = deque(i for i in all_ids if indeg[i] == 0)
    seen = 0
    while queue:
        cur = queue.popleft()
        seen += 1
        for nxt in graph[cur]:
            indeg[nxt] -= 1
            if indeg[nxt] == 0:
                queue.append(nxt)
    return seen != len(all_ids)


@dataclass
class Schedule:
    waves: list[list[Task]] = field(default_factory=list)


def topological_waves(dag: DAG) -> Schedule:
    """Group tasks into parallel-executable waves (Kahn's algorithm)."""
    dag.validate()
    indeg: dict[str, int] = defaultdict(int)
    deps: dict[str, list[str]] = defaultdict(list)
    by_id: dict[str, Task] = {}
    for n in dag.nodes:
        by_id[n.id] = n
        indeg.setdefault(n.id, 0)
        for d in n.depends_on:
            deps[d].append(n.id)
            indeg[n.id] += 1
    ready = [t for t in dag.nodes if indeg[t.id] == 0]
    schedule = Schedule()
    while ready:
        wave: list[Task] = []
        for task in ready[: dag.max_parallel]:
            wave.append(task)
        schedule.waves.append(wave)
        next_ready: list[Task] = []
        for task in ready:
            for child_id in deps[task.id]:
                indeg[child_id] -= 1
                if indeg[child_id] == 0:
                    next_ready.append(by_id[child_id])
        ready = ready[dag.max_parallel:] + next_ready
    return schedule
