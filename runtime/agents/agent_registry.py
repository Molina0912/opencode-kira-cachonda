"""In-memory registry of available agents with capability scoring."""

from __future__ import annotations

from dataclasses import dataclass, field

from runtime.core.errors import AgentNotFoundError
from runtime.core.types import AgentRef


@dataclass
class AgentSpec:
    ref: AgentRef
    description: str
    skills: frozenset[str] = field(default_factory=frozenset)
    domains: frozenset[str] = field(default_factory=frozenset)
    max_parallel: int = 1


class AgentRegistry:
    def __init__(self) -> None:
        self._agents: dict[str, AgentSpec] = {}

    def register(self, spec: AgentSpec) -> None:
        if spec.ref.name in self._agents:
            raise ValueError(f"agent {spec.ref.name} already registered")
        self._agents[spec.ref.name] = spec

    def get(self, name: str) -> AgentSpec:
        try:
            return self._agents[name]
        except KeyError as exc:
            raise AgentNotFoundError(name) from exc

    def find_best_match(self, domain: str, skills: frozenset[str]) -> AgentSpec:
        candidates = list(self._agents.values())
        if not candidates:
            raise AgentNotFoundError("no agents registered")
        scored = sorted(
            candidates,
            key=lambda a: (
                domain in a.domains,
                len(a.skills & skills),
            ),
            reverse=True,
        )
        return scored[0]

    def all(self) -> tuple[AgentSpec, ...]:
        return tuple(self._agents.values())


def default_registry() -> AgentRegistry:
    """Pre-seed with the canonical adadas agent roster."""
    reg = AgentRegistry()
    seed = [
        ("master-orchestrator", "orchestrator", "Top-level planner",
         {"planning", "delegation"}, {"meta"}),
        ("task-decomposer", "orchestrator", "DAG planner",
         {"planning"}, {"meta"}),
        ("code-generator", "specialist", "Production code",
         {"python", "typescript", "rust", "go"}, {"code"}),
        ("code-integrator", "specialist", "Merge specialist",
         {"merge", "diff3"}, {"code"}),
        ("research-scout", "specialist", "Web research",
         {"webfetch", "synthesis"}, {"research"}),
        ("formal-verifier", "specialist", "Invariants & property tests",
         {"hypothesis", "z3"}, {"verification"}),
        ("static-analyzer", "specialist", "Lint & SAST",
         {"ruff", "mypy", "eslint", "semgrep"}, {"quality"}),
        ("refactor-engineer", "specialist", "Semantic refactor",
         {"ast-grep", "refactor"}, {"code"}),
        ("devops-builder", "specialist", "CI/CD & containers",
         {"docker", "k8s", "terraform", "github-actions"}, {"devops"}),
        ("docs-writer", "specialist", "Docs & ADRs",
         {"markdown", "diagrams"}, {"docs"}),
        ("security-auditor", "specialist", "OWASP & secrets",
         {"owasp", "sca", "stride"}, {"security"}),
        ("test-architect", "specialist", "Test pyramid",
         {"pytest", "vitest", "playwright"}, {"testing"}),
        ("regression-validator", "reviewer", "Final gate",
         {"validation"}, {"quality"}),
        ("arbiter-agent", "reviewer", "Tie-breaker",
         {"scoring"}, {"meta"}),
    ]
    for name, role, desc, skills, domains in seed:
        reg.register(AgentSpec(
            ref=AgentRef(name=name, role=role),
            description=desc,
            skills=frozenset(skills),
            domains=frozenset(domains),
            max_parallel=2 if role == "specialist" else 1,
        ))
    return reg
