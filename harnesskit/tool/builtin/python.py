"""Execute a Python snippet and capture stdout / return value."""
from __future__ import annotations

import io
from contextlib import redirect_stdout, redirect_stderr

from ..base import Tool, ToolParam
from ...utils.errors import ToolError


class PythonTool(Tool):
    name = "python"
    description = "Run a Python expression/statement and return printed output."
    params = [
        ToolParam("code", "string", "Python code to execute", required=True),
    ]

    async def run(self, arguments, sandbox=None, **kw):
        code = arguments.get("code", "")
        if not code:
            raise ToolError("code is required")
        buf = io.StringIO()
        ns: dict = {}
        try:
            with redirect_stdout(buf), redirect_stderr(buf):
                exec(code, {"__builtins__": __builtins__}, ns)  # noqa: S102
        except Exception as e:
            raise ToolError(f"python exec failed: {e}") from e
        out = buf.getvalue()
        result = ns.get("result")
        if result is not None:
            out += f"\nresult = {result!r}"
        return out.strip() or "(no output)"
