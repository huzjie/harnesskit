"""Run several agents in parallel to compare answers."""
import asyncio
from harnesskit.runtime import Runtime
from harnesskit.agent.base import Agent, AgentConfig
from harnesskit.orchestration.parallel import ParallelOrchestrator

async def main():
    rt = Runtime()
    agents = [Agent(AgentConfig(name=f"agent-{i}"), rt.default_model()) for i in range(3)]
    results = await ParallelOrchestrator(agents).run("用一句话概括 AI 的未来")
    for i, r in enumerate(results):
        print(f"agent-{i}:", r.answer)

asyncio.run(main())
