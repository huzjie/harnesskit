"""Dispatch multiple model tool calls and collect results."""
from __future__ import annotations

from ..model.base import ToolCall
from .registry import ToolRegistry
from .executor_helper import run_tool


class ToolDispatcher:
    def __init__(self, registry: ToolRegistry, sandbox=None, timeout: float = 60.0):
        self.registry = registry
        self.sandbox = sandbox
        self.timeout = timeout

    async def dispatch(self, calls: list[ToolCall]) -> list[dict]:
        out = []
        for c in calls:
            out.append(await run_tool(self.registry, c, self.sandbox, self.timeout))
        return out
