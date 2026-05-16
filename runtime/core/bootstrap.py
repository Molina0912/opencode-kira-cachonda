"""Boot the adadas runtime. Wire registries and return a Kernel handle."""

from __future__ import annotations

from dataclasses import dataclass

from runtime.agents.agent_registry import AgentRegistry, default_registry
from runtime.commands.builtin_commands import register_builtin_commands
from runtime.commands.command_bus import CommandBus
from runtime.governance.rule_engine import RuleEngine
from runtime.governance.rule_loader import load_rules_from_dir
from runtime.skills.skill_registry import SkillRegistry, default_skill_registry
from runtime.utils.config import get_config


@dataclass
class Kernel:
    agents: AgentRegistry
    skills: SkillRegistry
    bus: CommandBus
    rules: RuleEngine


def boot() -> Kernel:
    cfg = get_config()
    agents = default_registry()
    skills = default_skill_registry(cfg.skills_dir)
    rules = RuleEngine()
    for rule in load_rules_from_dir(cfg.rules_dir):
        rules.register(rule)
    bus = CommandBus(rule_engine=rules)
    register_builtin_commands(bus)
    return Kernel(agents=agents, skills=skills, bus=bus, rules=rules)
