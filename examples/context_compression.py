"""Compress a long history into a summary."""
import asyncio
from harnesskit.runtime import Runtime
from harnesskit.context import ContextCompressor
from harnesskit.model.base import Message

async def main():
    rt = Runtime()
    comp = ContextCompressor(rt.default_model())
    msgs = [Message.system("you are helpful")] + [Message.user(f"turn {i}") for i in range(30)]
    out = await comp.compress(msgs)
    print("compressed to", len(out), "messages")

asyncio.run(main())
