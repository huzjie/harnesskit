"""Current date/time utilities."""
from __future__ import annotations

import datetime

from ..base import Tool, ToolParam


class DateTimeTool(Tool):
    name = "datetime"
    description = "Get current date/time or a delta between two ISO dates."
    params = [
        ToolParam("action", "string", "now|delta", enum=["now", "delta"], required=True),
        ToolParam("a", "string", "first ISO datetime"),
        ToolParam("b", "string", "second ISO datetime"),
        ToolParam("format", "string", "strftime format", default="%Y-%m-%d %H:%M:%S"),
    ]

    async def run(self, arguments, sandbox=None, **kw):
        action = arguments.get("action", "now")
        if action == "now":
            return datetime.datetime.now().strftime(arguments.get("format", "%Y-%m-%d %H:%M:%S"))
        a = datetime.datetime.fromisoformat(arguments["a"])
        b = datetime.datetime.fromisoformat(arguments["b"])
        return str(abs((b - a).total_seconds())) + " seconds"
