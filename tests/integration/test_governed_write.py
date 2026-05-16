"""Integration: writing a file passes through governance + audit."""

from __future__ import annotations

from pathlib import Path

from runtime.core.bootstrap import boot
from runtime.core.types import CommandEnvelope


def test_governed_write(tmp_path: Path) -> None:
    kernel = boot()
    target = tmp_path / "report.md"
    cmd = CommandEnvelope(
        name="file.write", actor="docs-writer",
        args={"path": str(target), "content": "# hi\n"},
    )
    result = kernel.bus.execute(cmd)
    assert result.ok
    assert target.read_text("utf-8").startswith("# hi")
