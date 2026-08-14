"""Query nested JSON with the json tool."""
import asyncio
from harnesskit.runtime import Runtime

async def main():
    rt = Runtime()
    tool = rt.tool_registry.get("json")
    out = await tool.run({"action": "query", "data": '{"a":{"b":[10,20,30]}}', "path": "a.b.1"})
    print("result:", out)

asyncio.run(main())
