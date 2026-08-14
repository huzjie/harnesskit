"""Run agents concurrently on the same task and merge answers."""
from __future__ import annotations

import asyncio

from .base import Orchestrator
from ..agent.base import AgentResult


class ParallelOrchestrator(Orchestrator):
    async def run(self, task, **kw):
        results = await asyncio.gather(*(a.run(task, **kw) for a in self.agents))
        return list(results)
