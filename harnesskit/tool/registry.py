"""Registry of tools with OpenAI-function schema export."""
from __future__ import annotations

from .base import Tool
from .schema import to_openai_function
from ..utils.errors import ToolError


class ToolRegistry:
    def __init__(self):
        self._tools: dict[str, Tool] = {}

    def register(self, tool: Tool) -> None:
        self._tools[tool.name] = tool

    def register_many(self, tools: list[Tool]) -> None:
        for t in tools:
            self.register(t)

    def get(self, name: str) -> Tool | None:
        return self._tools.get(name)

    def names(self) -> list[str]:
        return list(self._tools.keys())

    def as_functions(self) -> list[dict]:
        return [to_openai_function(t) for t in self._tools.values()]

    def __len__(self) -> int:
        return len(self._tools)
