"""Deterministic offline model for tests and demos — no network needed."""
from __future__ import annotations

from .base import Message, ModelProvider, ModelResponse, ToolCall


class MockProvider(ModelProvider):
    name = "mock"

    def __init__(self, script: list[dict] | None = None, **kw):
        self.script = script or []
        self._idx = 0

    async def complete(self, messages, *, tools=None, temperature=0.7,
                       max_tokens=4096, stop=None, **kw) -> ModelResponse:
        if self._idx < len(self.script):
            step = self.script[self._idx]
            self._idx += 1
            tcs = [ToolCall(id=str(i), name=t["tool"], arguments=t.get("args", {}))
                   for i, t in enumerate(step.get("tool_calls", []))]
            return ModelResponse(content=step.get("content", ""), tool_calls=tcs,
                                 usage={"total": 1})
        # default: answer the last user message deterministically
        last = next((m.content for m in reversed(messages) if m.role == "user"), "")
        return ModelResponse(content=f"[mock] received: {last}", usage={"total": 1})
