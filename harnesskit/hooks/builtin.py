"""Built-in hooks: logging, timing and metrics."""
from __future__ import annotations

import time

from .base import Hook, HookContext
from ..utils.logging import get_logger

log = get_logger("harnesskit.hooks")


class LoggingHook(Hook):
    name = "logging"

    async def on_start(self, ctx):
        log.info("[%s] start: %s", ctx.agent_name, ctx.task[:80])

    async def on_end(self, ctx):
        log.info("[%s] done after %s steps", ctx.agent_name, ctx.step_index)


class TimingHook(Hook):
    name = "timing"

    async def on_start(self, ctx):
        ctx.data["_t0"] = time.time()

    async def on_end(self, ctx):
        t0 = ctx.data.get("_t0")
        if t0:
            ctx.data["elapsed_sec"] = round(time.time() - t0, 3)


class MetricsHook(Hook):
    name = "metrics"

    def __init__(self):
        self.steps = 0
        self.runs = 0

    async def on_step(self, ctx):
        self.steps += 1

    async def on_end(self, ctx):
        self.runs += 1
        log.info("metrics: runs=%d total_steps=%d", self.runs, self.steps)
