"""Discover and index skills from the ``skills/`` directory tree."""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

_FRONT_MATTER_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n", re.DOTALL)


@dataclass(frozen=True)
class SkillRef:
    name: str
    path: Path
    description: str
    triggers: tuple[str, ...] = field(default_factory=tuple)


class SkillRegistry:
    def __init__(self) -> None:
        self._skills: dict[str, SkillRef] = {}

    def register(self, skill: SkillRef) -> None:
        self._skills[skill.name] = skill  # idempotent re-register

    def get(self, name: str) -> SkillRef | None:
        return self._skills.get(name)

    def all(self) -> tuple[SkillRef, ...]:
        return tuple(self._skills.values())

    def find(self, query: str) -> list[SkillRef]:
        q = query.lower()
        results = []
        for skill in self._skills.values():
            score = 0
            if q in skill.name.lower():
                score += 3
            if q in skill.description.lower():
                score += 2
            if any(q in t.lower() for t in skill.triggers):
                score += 1
            if score:
                results.append((score, skill))
        results.sort(key=lambda p: -p[0])
        return [s for _, s in results]


def discover(skills_dir: Path) -> list[SkillRef]:
    refs: list[SkillRef] = []
    if not skills_dir.exists():
        return refs
    for path in sorted(skills_dir.rglob("SKILL.md")):
        meta = _parse_front_matter(path.read_text("utf-8"))
        refs.append(SkillRef(
            name=meta.get("name", path.parent.name),
            path=path,
            description=meta.get("description", ""),
            triggers=tuple(meta.get("triggers", ())),
        ))
    return refs


def default_skill_registry(skills_dir: Path) -> SkillRegistry:
    reg = SkillRegistry()
    for skill in discover(skills_dir):
        reg.register(skill)
    return reg


def _parse_front_matter(text: str) -> dict[str, object]:
    match = _FRONT_MATTER_RE.match(text)
    if not match:
        return {}
    body = match.group(1)
    data: dict[str, object] = {}
    for line in body.splitlines():
        if ":" not in line:
            continue
        key, _, value = line.partition(":")
        data[key.strip()] = value.strip()
    return data
