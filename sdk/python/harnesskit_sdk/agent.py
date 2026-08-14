"""High-level agent wrapper over the SDK client."""
from __future__ import annotations

from .client import Client


class Agent:
    def __init__(self, client: Client | None = None, *, loop: str = "react",
                 tools: list[str] | None = None, system_prompt: str | None = None):
        self.client = client or Client()
        self.loop = loop
        self.tools = tools or []
        self.system_prompt = system_prompt

    async def run(self, task: str, **kw) -> "AgentResult":
        import asyncio
        return await asyncio.to_thread(
            self.client.chat, task, loop=self.loop, tools=self.tools,
            system_prompt=self.system_prompt, **kw)

    def run_sync(self, task: str, **kw):
        return self.client.chat(task, loop=self.loop, tools=self.tools,
                                system_prompt=self.system_prompt, **kw)
