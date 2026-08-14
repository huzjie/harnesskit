"""Deterministic scripted mock for reproducible demos."""
import asyncio

from harnesskit.runtime import Runtime
from harnesskit.agent.base import AgentConfig
from harnesskit.model.mock import MockProvider


async def main():
    rt = Runtime()
    scripted = MockProvider(script=[
        {"content": "Let me check the time.",
         "tool_calls": [{"tool": "shell", "args": {"command": "date"}}]},
        {"content": "The current date is shown above."},
    ])
    rt.model_registry.register("scripted", scripted)
    cfg = AgentConfig(name="demo", loop="react", tools=["shell"])
    # run with default model would use mock; force scripted via controller
    from harnesskit.agent.controller import AgentController
    ctl = AgentController(scripted, rt.tool_registry, rt.memory, rt.sandbox)
    result = await ctl.run(cfg, "What is today's date?")
    for s in result.steps:
        print(f"[{s.kind}] {s.tool_name or ''} {s.content or s.tool_output}")


if __name__ == "__main__":
    asyncio.run(main())
