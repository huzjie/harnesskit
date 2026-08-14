"""High-level context manager tying window + compressor together."""
from __future__ import annotations

from ..model.base import Message, ModelProvider
from .window import ContextWindow
from .compressor import ContextCompressor


class ContextManager:
    def __init__(self, model: ModelProvider, max_tokens: int = 100_000):
        self.window = ContextWindow(max_tokens)
        self.compressor = ContextCompressor(model, self.window)

    async def prepare(self, messages: list[Message]) -> list[Message]:
        return await self.compressor.compress(messages)
