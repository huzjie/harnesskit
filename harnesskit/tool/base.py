"""Tool contract: every tool exposes params + an async run()."""
from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any


@dataclass
class ToolParam:
    name: str
    type: str = "string"           # string|integer|number|boolean|array|object
    description: str = ""
    required: bool = False
    enum: list | None = None
    default: Any = None


@dataclass
class ToolResult:
    output: Any
    ok: bool = True
    error: str | None = None
    meta: dict = field(default_factory=dict)


class Tool(ABC):
    name: str = "tool"
    description: str = ""
    params: list[ToolParam] = field(default_factory=list)

    @abstractmethod
    async def run(self, arguments: dict[str, Any], sandbox=None, **kw) -> Any:
        raise NotImplementedError

    def to_schema(self) -> dict:
        props = {}
        required = []
        for p in self.params:
            prop: dict = {"type": p.type, "description": p.description}
            if p.enum is not None:
                prop["enum"] = p.enum
            if p.default is not None:
                prop["default"] = p.default
            props[p.name] = prop
            if p.required:
                required.append(p.name)
        return {"type": "object", "properties": props, "required": required}
