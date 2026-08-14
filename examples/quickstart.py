"""Minimal harnesskit usage with the built-in mock model (no network)."""
import asyncio

from harnesskit.runtime import Runtime
from harnesskit.agent.base import AgentConfig


async def main():
    rt = Runtime()  # defaults to mock model
    cfg = AgentConfig(
        name="demo",
        loop="react",
        system_prompt="You are a concise assistant.",
    )
    result = await rt.run_agent(cfg, "What is an AI agent runtime?")
    print("answer:", result.answer)
    print("steps:", len(result.steps), "tokens:", result.total_tokens)


if __name__ == "__main__":
    asyncio.run(main())
