"""Run agents one after another, chaining outputs."""
from __future__ import annotations

from .base import Orchestrator
from ..agent.base import AgentResult


class SequentialOrchestrator(Orchestrator):
    async def run(self, task, **kw):
        results: list[AgentResult] = []
        carry = task
        for agent in self.agents:
            r = await agent.run(carry, **kw)
            results.append(r)
            if r.ok:
                carry = r.answer
            else:
                break
        return results
