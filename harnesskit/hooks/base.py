"""Lifecycle hook contract: on_* callbacks fire around agent steps."""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class HookContext:
    agent_name: str = ""
    task: str = ""
    step_index: int = 0
    data: dict[str, Any] = field(default_factory=dict)


class Hook:
    name: str = "hook"

    async def on_start(self, ctx: HookContext) -> None:
        pass

    async def on_step(self, ctx: HookContext) -> None:
        pass

    async def on_end(self, ctx: HookContext) -> None:
        pass
