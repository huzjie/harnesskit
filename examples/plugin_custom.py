"""Write and register a custom tool plugin on the fly."""
import asyncio

from harnesskit.runtime import Runtime
from harnesskit.agent.base import AgentConfig
from harnesskit.tool.base import Tool, ToolParam


class TimeTool(Tool):
    name = "current_time"
    description = "Return the current local time."
    params = [ToolParam("format", "string", "strftime format", default="%Y-%m-%d %H:%M:%S")]

    async def run(self, arguments, sandbox=None, **kw):
        import datetime
        return datetime.datetime.now().strftime(arguments.get("format", "%Y-%m-%d %H:%M:%S"))


async def main():
    rt = Runtime()
    rt.tool_registry.register(TimeTool())
    cfg = AgentConfig(name="clock", loop="react", tools=["current_time"])
    result = await rt.run_agent(cfg, "What time is it?")
    print(result.answer)


if __name__ == "__main__":
    asyncio.run(main())
