"""Attach lifecycle hooks to observe an agent run."""
import asyncio
from harnesskit.runtime import Runtime
from harnesskit.agent.base import AgentConfig
from harnesskit.hooks import LoggingHook, TimingHook

async def main():
    rt = Runtime()
    hooks = [LoggingHook(), TimingHook()]
    from harnesskit.hooks.base import HookContext
    from harnesskit.hooks.manager import HookManager
    hm = HookManager(hooks)
    ctx = HookContext(agent_name="demo", task="ping")
    await hm.on_start(ctx)
    r = await rt.run_agent(AgentConfig(name="demo"), "说一句你好")
    await hm.on_end(ctx)
    print("answer:", r.answer, "| elapsed:", ctx.data.get("elapsed_sec"))

asyncio.run(main())
