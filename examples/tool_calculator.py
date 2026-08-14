"""Use the calculator tool with the mock model."""
import asyncio
from harnesskit.runtime import Runtime
from harnesskit.agent.base import AgentConfig

async def main():
    rt = Runtime()
    cfg = AgentConfig(name="calc", loop="react", tools=["calculator"])
    r = await rt.run_agent(cfg, "用计算器算一下 (2+3)*4 等于多少")
    print(r.answer)

asyncio.run(main())
