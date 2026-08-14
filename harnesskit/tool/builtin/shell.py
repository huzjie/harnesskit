"""Run a shell command inside the sandbox (if any) or locally."""
from __future__ import annotations

import asyncio

from ..base import Tool, ToolParam
from ...utils.errors import ToolError


class ShellTool(Tool):
    name = "shell"
    description = "Execute a shell command and return stdout/stderr/exit code."
    params = [
        ToolParam("command", "string", "The command to run", required=True),
        ToolParam("timeout", "integer", "Timeout in seconds", default=30),
    ]

    async def run(self, arguments, sandbox=None, **kw):
        cmd = arguments.get("command")
        if not cmd:
            raise ToolError("command is required")
        timeout = int(arguments.get("timeout", 30))
        if sandbox and hasattr(sandbox, "run_command"):
            return await sandbox.run_command(cmd, timeout=timeout)
        proc = await asyncio.create_subprocess_shell(
            cmd, stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE)
        try:
            out, err = await asyncio.wait_for(proc.communicate(), timeout=timeout)
        except asyncio.TimeoutError:
            proc.kill()
            raise ToolError(f"command timed out after {timeout}s") from None
        return {
            "exit_code": proc.returncode,
            "stdout": out.decode("utf-8", "replace")[:20000],
            "stderr": err.decode("utf-8", "replace")[:20000],
        }
