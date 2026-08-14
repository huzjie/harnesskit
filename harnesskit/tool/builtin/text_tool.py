"""Text transformation utilities."""
from __future__ import annotations

from ..base import Tool, ToolParam


class TextTool(Tool):
    name = "text_transform"
    description = "Transform text: uppercase/lowercase/count/truncate/reverse."
    params = [
        ToolParam("text", "string", "Input text", required=True),
        ToolParam("action", "string", "action", enum=["upper", "lower", "count", "truncate", "reverse"], required=True),
        ToolParam("limit", "integer", "limit for truncate", default=1000),
    ]

    async def run(self, arguments, sandbox=None, **kw):
        t = arguments.get("text", "")
        a = arguments.get("action")
        if a == "upper":
            return t.upper()
        if a == "lower":
            return t.lower()
        if a == "count":
            return {"chars": len(t), "words": len(t.split()), "lines": t.count("\n") + 1}
        if a == "truncate":
            return t[:arguments.get("limit", 1000)]
        if a == "reverse":
            return t[::-1]
        return t
