"""Execute tool calls from the model and shape results back into messages."""
from __future__ import annotations

import time

from ..model.base import ToolCall
from ..tool.registry import ToolRegistry
from ..utils.errors import ToolError
from ..utils.logging import get_logger

log = get_logger("harnesskit.agent.executor")


class ToolExecutor:
    def __init__(self, tools: ToolRegistry, sandbox=None, timeout: float = 60.0):
        self.tools = tools
        self.sandbox = sandbox
        self.timeout = timeout

    async def execute(self, call: ToolCall) -> str:
        tool = self.tools.get(call.name)
        if tool is None:
            return f"ERROR: unknown tool '{call.name}'"
        t0 = time.time()
        try:
            result = await tool.run(call.arguments, sandbox=self.sandbox)
            elapsed = (time.time() - t0) * 1000
            log.info("tool %s ok in %.0fms", call.name, elapsed)
            return self._format(result)
        except ToolError as e:
            log.warning("tool %s failed: %s", call.name, e)
            return f"ERROR: {e}"
        except Exception as e:  # noqa: BLE001
            log.exception("tool %s crashed", call.name)
            return f"ERROR: unhandled {type(e).__name__}: {e}"

    @staticmethod
    def _format(result) -> str:
        if result is None:
            return "(no output)"
        if isinstance(result, str):
            return result
        import json
        return json.dumps(result, ensure_ascii=False, default=str)
