"""Shared tool execution helper (used by dispatcher & agent executor)."""
from __future__ import annotations

from ..model.base import ToolCall
from .registry import ToolRegistry
from ..utils.errors import ToolError


async def run_tool(registry: ToolRegistry, call: ToolCall, sandbox=None,
                   timeout: float = 60.0) -> dict:
    tool = registry.get(call.name)
    if tool is None:
        return {"name": call.name, "ok": False, "output": f"unknown tool '{call.name}'"}
    try:
        out = await tool.run(call.arguments, sandbox=sandbox)
        return {"name": call.name, "ok": True, "output": out}
    except ToolError as e:
        return {"name": call.name, "ok": False, "output": str(e)}
    except Exception as e:  # noqa: BLE001
        return {"name": call.name, "ok": False, "output": f"{type(e).__name__}: {e}"}
