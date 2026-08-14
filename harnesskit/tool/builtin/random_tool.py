"""Random number / choice generator."""
from __future__ import annotations

import random

from ..base import Tool, ToolParam


class RandomTool(Tool):
    name = "random"
    description = "Generate random integers, floats or pick a random choice."
    params = [
        ToolParam("action", "string", "int|float|choice", enum=["int", "float", "choice"], required=True),
        ToolParam("min", "number", "min (int/float)"),
        ToolParam("max", "number", "max (int/float)"),
        ToolParam("choices", "array", "list of choices (for choice)"),
    ]

    async def run(self, arguments, sandbox=None, **kw):
        a = arguments.get("action")
        if a == "int":
            return random.randint(int(arguments.get("min", 0)), int(arguments.get("max", 100)))
        if a == "float":
            return random.uniform(arguments.get("min", 0), arguments.get("max", 1))
        if a == "choice":
            return random.choice(arguments.get("choices", []))
        return None
