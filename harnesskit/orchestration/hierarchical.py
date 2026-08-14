"""A leader agent decomposes the task and delegates to workers."""
from __future__ import annotations

import json

from .base import Orchestrator
from ..agent.base import AgentResult
from ..model.base import Message
from ..utils.json_utils import extract_json


class HierarchicalOrchestrator(Orchestrator):
    """agents[0] is the leader; the rest are workers."""

    def __init__(self, agents):
        super().__init__(agents)
        self.leader = agents[0]
        self.workers = agents[1:]

    async def run(self, task, **kw):
        resp = await self.leader.model.complete([
            Message.system("Decompose the task into subtasks as JSON "
                           "{\"subtasks\": [\"...\", \"...\"]}."),
            Message.user(task)])
        data = extract_json(resp.content or "")
        subtasks = data.get("subtasks", [task]) if isinstance(data, dict) else [task]
        results = []
        for i, sub in enumerate(subtasks):
            worker = self.workers[i % len(self.workers)] if self.workers else self.leader
            r = await worker.run(sub, **kw)
            results.append(r)
        # leader synthesizes
        synth = await self.leader.model.complete([
            Message.system("Synthesize the worker answers into one final answer."),
            Message.user(json.dumps([r.answer for r in results], ensure_ascii=False))])
        results.append(AgentResult(True, synth.content))
        return results
