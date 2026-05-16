"""Integration: boot the kernel against the real repo layout."""

from __future__ import annotations

from runtime.core.bootstrap import boot


def test_boot_loads_rules_agents_skills_commands() -> None:
    kernel = boot()
    assert len(list(kernel.rules.rules())) >= 4
    assert len(kernel.agents.all()) >= 10
    assert len(kernel.skills.all()) >= 5
    assert "file.write" in kernel.bus.list_commands()
