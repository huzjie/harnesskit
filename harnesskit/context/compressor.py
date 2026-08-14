"""Compress old messages into a summary to fit the context window."""
from __future__ import annotations

from ..model.base import Message, ModelProvider
from .window import ContextWindow


class ContextCompressor:
    def __init__(self, model: ModelProvider, window: ContextWindow | None = None):
        self.model = model
        self.window = window or ContextWindow()

    async def compress(self, messages: list[Message]) -> list[Message]:
        if self.window.fits(messages):
            return messages
        # summarize the middle chunk
        head = messages[:1]
        tail = messages[-6:]
        middle = messages[1:-6]
        if not middle:
            return self.window.trim(messages)
        text = "\n".join(f"{m.role}: {m.content[:500]}" for m in middle)
        resp = await self.model.complete([
            Message.system("Summarize the following conversation turns, preserving "
                           "key facts, decisions and context."),
            Message.user(text[:20000])])
        summary = Message.assistant("[conversation summary]\n" + resp.content)
        return head + [summary] + tail
