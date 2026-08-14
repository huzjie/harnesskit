"""Compress a conversation into a rolling summary."""
from __future__ import annotations

from ..model.base import Message, ModelProvider


class MemorySummarizer:
    def __init__(self, model: ModelProvider, max_history: int = 20):
        self.model = model
        self.max_history = max_history

    async def summarize(self, messages: list[Message]) -> str:
        if len(messages) <= self.max_history:
            return ""
        text = "\n".join(f"{m.role}: {m.content}" for m in messages)
        resp = await self.model.complete(
            [Message.system("Summarize the conversation below into a concise "
                            "running summary preserving key facts and decisions."),
             Message.user(text[:30000])])
        return resp.content
