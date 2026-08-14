"""Local subprocess sandbox with policy checks and resource limits."""
from __future__ import annotations

import asyncio
import os
from pathlib import Path

from .base import Sandbox
from .policy import SandboxPolicy
from ..utils.errors import SandboxError


class SubprocessSandbox(Sandbox):
    def __init__(self, workspace: str | None = None,
                 policy: SandboxPolicy | None = None, **kw):
        self.workspace = Path(workspace) if workspace else Path.cwd()
        self.workspace.mkdir(parents=True, exist_ok=True)
        self.policy = policy or SandboxPolicy(workspace=str(self.workspace))

    async def run_command(self, command, *, timeout=30, env=None):
        if not self.policy.is_command_allowed(command):
            raise SandboxError(f"command denied by policy: {command[:80]}")
        t = min(timeout, self.policy.max_timeout)
        full_env = os.environ.copy()
        full_env.update(env or {})
        try:
            proc = await asyncio.create_subprocess_shell(
                command, cwd=str(self.workspace), env=full_env,
                stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE)
            out, err = await asyncio.wait_for(proc.communicate(), timeout=t)
        except asyncio.TimeoutError:
            proc.kill()
            raise SandboxError(f"command timed out after {t}s") from None
        return {
            "exit_code": proc.returncode,
            "stdout": out.decode("utf-8", "replace")[:self.policy.max_output],
            "stderr": err.decode("utf-8", "replace")[:self.policy.max_output],
        }
