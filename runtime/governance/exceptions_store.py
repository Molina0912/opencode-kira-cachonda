"""Time-bound rule exceptions, persisted to disk."""

from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import date
from pathlib import Path


@dataclass(frozen=True)
class Exception_:
    rule_id: str
    reason: str
    expires: date
    approved_by: str = "system"

    def is_active(self, today: date | None = None) -> bool:
        today = today or date.today()
        return today <= self.expires


class ExceptionsStore:
    def __init__(self, path: Path) -> None:
        self.path = path
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if not self.path.exists():
            self.path.write_text("[]", "utf-8")

    def load(self) -> list[Exception_]:
        data = json.loads(self.path.read_text("utf-8"))
        return [
            Exception_(
                rule_id=r["rule_id"],
                reason=r["reason"],
                expires=date.fromisoformat(r["expires"]),
                approved_by=r.get("approved_by", "system"),
            )
            for r in data
        ]

    def add(self, exc: Exception_) -> None:
        data = json.loads(self.path.read_text("utf-8"))
        data.append({
            "rule_id": exc.rule_id,
            "reason": exc.reason,
            "expires": exc.expires.isoformat(),
            "approved_by": exc.approved_by,
        })
        self.path.write_text(json.dumps(data, indent=2), "utf-8")

    def is_excepted(self, rule_id: str, today: date | None = None) -> bool:
        return any(e.rule_id == rule_id and e.is_active(today) for e in self.load())
