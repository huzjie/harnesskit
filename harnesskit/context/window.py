"""Sliding context window with token estimation."""
from __future__ import annotations

from ..model.base import Message


class ContextWindow:
    def __init__(self, max_tokens: int = 100_000):
        self.max_tokens = max_tokens

    @staticmethod
    def estimate_tokens(text: str) -> int:
        # rough heuristic: ~4 chars per token for CJK-heavy, ~4 for latin
        return max(1, len(text) // 4)

    def fits(self, messages: list[Message]) -> bool:
        return sum(self.estimate_tokens(m.content) for m in messages) <= self.max_tokens

    def trim(self, messages: list[Message]) -> list[Message]:
        if self.fits(messages):
            return messages
        out = messages[:1]  # keep system
        budget = self.max_tokens - self.estimate_tokens(out[0].content if out else "")
        for m in reversed(messages[1:]):
            cost = self.estimate_tokens(m.content)
            if cost <= budget:
                out.insert(1, m)
                budget -= cost
        return out
