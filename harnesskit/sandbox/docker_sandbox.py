"""Docker sandbox — runs commands inside a container (requires docker CLI)."""
from __future__ import annotations

from .base import Sandbox
from .policy import SandboxPolicy
from .subprocess_sandbox import SubprocessSandbox
from ..utils.errors import SandboxError


class DockerSandbox(SubprocessSandbox):
    def __init__(self, image: str = "python:3.12-slim", workspace: str | None = None,
                 policy: SandboxPolicy | None = None, network: bool = False, **kw):
        super().__init__(workspace=workspace, policy=policy)
        self.image = image
        self.network = network

    async def run_command(self, command, *, timeout=30, env=None):
        net = "" if self.network else "--network none "
        full = (f"docker run --rm {net}-v {self.workspace}:/workspace "
                f"-w /workspace {self.image} sh -c {command!r}")
        return await super().run_command(full, timeout=timeout, env=env)
