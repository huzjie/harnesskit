"""Sandbox security policy (allow/deny lists, resource caps)."""
from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class SandboxPolicy:
    allow_network: bool = True
    allow_write: bool = True
    allow_exec: bool = True
    deny_commands: list[str] = field(default_factory=lambda: [
        "rm -rf /", "mkfs", "dd if=/dev/zero", ":(){ :|:& };:",
    ])
    max_timeout: int = 300
    max_output: int = 100_000
    workspace: str | None = None

    def is_command_allowed(self, command: str) -> bool:
        lowered = command.lower()
        return not any(d in lowered for d in self.deny_commands)
