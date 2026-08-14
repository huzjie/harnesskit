"""Persist memory across runs with the SQLite backend."""
import asyncio
from harnesskit.runtime import Runtime
from harnesskit.memory.sqlite_store import SqliteMemoryStore

async def main():
    rt = Runtime({"memory": {"backend": "sqlite", "path": "data/memory.db"}})
    rt.memory.put("favorite_color", "blue", scope="user")
    print("stored:", rt.memory.get("favorite_color", scope="user"))

asyncio.run(main())
