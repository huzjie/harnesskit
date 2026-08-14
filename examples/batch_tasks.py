"""Process a batch of tasks through one agent."""
import asyncio
from harnesskit.runtime import Runtime
from harnesskit.agent.base import AgentConfig

TASKS = ["你好", "1+1=?", "请用一句话介绍你自己"]

async def main():
    rt = Runtime()
    cfg = AgentConfig(name="batch", loop="react")
    for t in TASKS:
        r = await rt.run_agent(cfg, t)
        print(f"Q: {t}\nA: {r.answer}\n")

asyncio.run(main())
