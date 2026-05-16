"""Multi-agent runtime."""

from runtime.agents.aap_protocol import PROTOCOL_VERSION, decode, encode
from runtime.agents.agent_registry import AgentRegistry, AgentSpec, default_registry
from runtime.agents.conflict_resolver import Candidate, consensus_strength, resolve
from runtime.agents.resource_tracker import Budget, ResourceTracker, Usage
from runtime.agents.scheduler import DAG, Schedule, topological_waves

__all__ = [
    "DAG",
    "PROTOCOL_VERSION",
    "AgentRegistry",
    "AgentSpec",
    "Budget",
    "Candidate",
    "ResourceTracker",
    "Schedule",
    "Usage",
    "consensus_strength",
    "decode",
    "default_registry",
    "encode",
    "resolve",
    "topological_waves",
]
