"""JSON parse / query tool."""
from __future__ import annotations

import json

from ..base import Tool, ToolParam
from ...utils.errors import ToolError


class JsonTool(Tool):
    name = "json"
    description = "Parse or query JSON data."
    params = [
        ToolParam("action", "string", "parse|query|stringify", enum=["parse", "query", "stringify"], required=True),
        ToolParam("data", "string", "JSON string", required=True),
        ToolParam("path", "string", "dotted path for query, e.g. a.b.0"),
    ]

    async def run(self, arguments, sandbox=None, **kw):
        action = arguments.get("action")
        raw = arguments.get("data", "")
        try:
            obj = json.loads(raw)
        except Exception as e:
            raise ToolError(f"invalid JSON: {e}") from e
        if action == "parse":
            return obj
        if action == "stringify":
            return json.dumps(obj, ensure_ascii=False)
        if action == "query":
            node = obj
            for part in (arguments.get("path") or "").split("."):
                if part == "":
                    continue
                if isinstance(node, list) and part.isdigit():
                    node = node[int(part)]
                elif isinstance(node, dict):
                    node = node[part]
                else:
                    raise ToolError(f"cannot descend into {type(node).__name__}")
            return node
