"""Run all registered hooks around an agent run."""
from __future__ import annotations

from .base import Hook, HookContext


class HookManager:
    def __init__(self, hooks: list[Hook] | None = None):
        self.hooks = hooks or []

    def register(self, hook: Hook) -> None:
        self.hooks.append(hook)

    async def on_start(self, ctx: HookContext):
        for h in self.hooks:
            await h.on_start(ctx)

    async def on_step(self, ctx: HookContext):
        for h in self.hooks:
            await h.on_step(ctx)

    async def on_end(self, ctx: HookContext):
        for h in self.hooks:
            await h.on_end(ctx)
