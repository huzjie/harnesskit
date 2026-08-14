"""Orchestrate multiple agents in sequence and parallel."""
import asyncio

from harnesskit.runtime import Runtime
from harnesskit.agent.base import Agent, AgentConfig
from harnesskit.orchestration.sequential import SequentialOrchestrator
from harnesskit.orchestration.parallel import ParallelOrchestrator


async def main():
    rt = Runtime()
    a1 = Agent(AgentConfig(name="planner", loop="react"), rt.default_model())
    a2 = Agent(AgentConfig(name="writer", loop="react"), rt.default_model())

    print("== sequential ==")
    results = await SequentialOrchestrator([a1, a2]).run("Draft a one-line project slogan.")
    for r in results:
        print(" -", r.answer)

    print("== parallel ==")
    results = await ParallelOrchestrator([a1, a2]).run("Give one word: creativity.")
    for r in results:
        print(" -", r.answer)


if __name__ == "__main__":
    asyncio.run(main())
