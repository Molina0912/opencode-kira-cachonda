"""Deterministic tie-breaker for parallel agent outputs."""

from __future__ import annotations

from dataclasses import dataclass
from difflib import SequenceMatcher
from typing import Any


@dataclass
class Candidate:
    agent: str
    payload: dict[str, Any]
    score: float = 0.0


def _similarity(a: str, b: str) -> float:
    return SequenceMatcher(None, a, b).ratio()


def resolve(candidates: list[Candidate], rubric: dict[str, float] | None = None) -> Candidate:
    """Pick a winner. Falls back to highest-scoring; ties broken by agent name."""
    if not candidates:
        raise ValueError("no candidates to resolve")
    if len(candidates) == 1:
        return candidates[0]

    rubric = rubric or {
        "passes_gates": 0.30,
        "smaller_diff": 0.15,
        "coverage_delta": 0.20,
        "complexity": 0.15,
        "docs_quality": 0.10,
        "style_consistency": 0.10,
    }
    for c in candidates:
        gates = float(c.payload.get("passes_gates", 0.0))
        diff_size = float(c.payload.get("diff_size", 0.0)) or 1.0
        coverage = float(c.payload.get("coverage_delta", 0.0))
        complexity = float(c.payload.get("complexity", 0.0)) or 1.0
        docs = float(c.payload.get("docs_quality", 0.0))
        style = float(c.payload.get("style_consistency", 0.0))
        c.score = (
            rubric["passes_gates"] * gates
            + rubric["smaller_diff"] * (1.0 / diff_size)
            + rubric["coverage_delta"] * coverage
            + rubric["complexity"] * (1.0 / complexity)
            + rubric["docs_quality"] * docs
            + rubric["style_consistency"] * style
        )
    candidates.sort(key=lambda c: (-c.score, c.agent))
    return candidates[0]


def consensus_strength(candidates: list[Candidate]) -> float:
    """Return [0..1] similarity across candidates' textual payloads."""
    if len(candidates) < 2:
        return 1.0
    texts = [str(c.payload) for c in candidates]
    ratios = []
    for i in range(len(texts)):
        for j in range(i + 1, len(texts)):
            ratios.append(_similarity(texts[i], texts[j]))
    return sum(ratios) / len(ratios) if ratios else 0.0
