"""Multi-agent orchestration base."""
from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any

from ..agent.base import Agent, AgentConfig, AgentResult


class Orchestrator(ABC):
    def __init__(self, agents: list[Agent]):
        self.agents = agents

    @abstractmethod
    async def run(self, task: str, **kw) -> list[AgentResult]:
        raise NotImplementedError
