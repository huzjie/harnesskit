"""AgentController — dispatches a run to the configured loop strategy."""
from __future__ import annotations

import time
from typing import AsyncIterator

from ..model.base import ModelProvider
from ..tool.registry import ToolRegistry
from ..utils.errors import HarnessKitError
from .base import AgentConfig, AgentResult
from .react import ReActLoop
from .plan_execute import PlanExecuteLoop
from .autonomous import AutonomousLoop

_LOOPS = {"react": ReActLoop, "plan-execute": PlanExecuteLoop, "autonomous": AutonomousLoop}


class AgentController:
    def __init__(self, model: ModelProvider, tools: ToolRegistry | None = None,
                 memory=None, sandbox=None):
        self.model = model
        self.tools = tools or ToolRegistry()
        self.memory = memory
        self.sandbox = sandbox

    def _loop(self, kind: str):
        cls = _LOOPS.get(kind)
        if cls is None:
            raise HarnessKitError(f"unknown loop strategy '{kind}'")
        return cls(self.model, self.tools, self.memory, self.sandbox)

    async def run(self, config: AgentConfig, task: str, **kw) -> AgentResult:
        t0 = time.time()
        result = await self._loop(config.loop).run(config, task, **kw)
        result.elapsed_ms = (time.time() - t0) * 1000
        return result

    async def stream(self, config: AgentConfig, task: str, **kw) -> AsyncIterator[dict]:
        result = await self.run(config, task, **kw)
        for step in result.steps:
            yield step.to_dict()
        yield {"kind": "result", "answer": result.answer, "ok": result.ok,
               "total_tokens": result.total_tokens, "elapsed_ms": result.elapsed_ms}
