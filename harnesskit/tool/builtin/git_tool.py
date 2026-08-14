"""Run read-only git commands in the workspace."""
from __future__ import annotations

from ..base import Tool, ToolParam
from ...utils.errors import ToolError

_READONLY = {"status": "status --porcelain", "log": "log --oneline -20",
             "diff": "diff --stat", "branch": "branch --list", "remote": "remote -v"}


class GitTool(Tool):
    name = "git"
    description = "Run a read-only git command (status/log/diff/branch/remote)."
    params = [
        ToolParam("command", "string", "git command", enum=list(_READONLY), required=True),
    ]

    async def run(self, arguments, sandbox=None, **kw):
        cmd = arguments.get("command")
        if cmd not in _READONLY:
            raise ToolError(f"git command '{cmd}' not allowed (read-only only)")
        import asyncio
        full = "git " + _READONLY[cmd]
        proc = await asyncio.create_subprocess_shell(
            full, stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE)
        out, err = await proc.communicate()
        return {"exit_code": proc.returncode, "stdout": out.decode("utf-8", "replace")[:20000],
                "stderr": err.decode("utf-8", "replace")[:2000]}
