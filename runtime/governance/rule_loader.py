"""Load rule definitions from ``rules/*/*.md`` front-matter or ``*.yaml``."""

from __future__ import annotations

import json
from collections.abc import Iterable
from pathlib import Path

from runtime.governance.rule_engine import Rule


def load_rules_from_dir(rules_dir: Path) -> Iterable[Rule]:
    """Yield Rule objects from the *.rule.json* manifests in a directory tree."""
    if not rules_dir.exists():
        return ()
    for manifest in sorted(rules_dir.rglob("*.rule.json")):
        data = json.loads(manifest.read_text("utf-8"))
        yield Rule(
            id=data["id"],
            title=data["title"],
            category=data.get("category", "medium"),
            severity=data.get("severity", "warn"),
            priority=int(data.get("priority", 100)),
            applies_to=tuple(data.get("applies_to", ["command"])),
            predicate_ref=data["predicate"],
            remediation=data.get("remediation", ""),
            exceptions=tuple(data.get("exceptions", ())),
        )
