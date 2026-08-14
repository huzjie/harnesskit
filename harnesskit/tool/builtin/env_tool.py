"""Read (allow-listed) environment variables."""
from __future__ import annotations

import os

from ..base import Tool, ToolParam

_ALLOWED = {"HOME", "USER", "PATH", "LANG", "TZ", "SHELL", "PWD", "HOSTNAME"}


class EnvTool(Tool):
    name = "env"
    description = "Read an allow-listed environment variable."
    params = [ToolParam("name", "string", "variable name", required=True)]

    async def run(self, arguments, sandbox=None, **kw):
        name = arguments.get("name", "").upper()
        if name not in _ALLOWED:
            return f"(denied: {name})"
        return os.environ.get(name, "")
