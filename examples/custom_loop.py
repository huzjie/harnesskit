"""Implement a custom one-shot loop (no tool loop, just answer)."""
import asyncio
from harnesskit.runtime import Runtime
from harnesskit.agent.base import AgentConfig, AgentResult, AgentStep
from harnesskit.model.base import Message

class OneShotLoop:
    def __init__(self, model, tools, memory=None, sandbox=None):
        self.model = model
    async def run(self, config, task, **kw):
        resp = await self.model.complete([Message.system(config.system_prompt), Message.user(task)])
        return AgentResult(True, resp.content, [AgentStep(0, "answer", resp.content)])

async def main():
    rt = Runtime()
    from harnesskit.agent.controller import AgentController
    ctl = AgentController(rt.default_model(), rt.tool_registry)
    ctl._LOOPS = None  # not used here; we run the loop directly
    r = await OneShotLoop(rt.default_model(), rt.tool_registry).run(AgentConfig(), "说一句你好")
    print(r.answer)

asyncio.run(main())
