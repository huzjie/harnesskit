"""Sandbox execution contract."""
from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path
from typing import Any


class Sandbox(ABC):
    workspace: Path | None = None

    @abstractmethod
    async def run_command(self, command: str, *, timeout: int = 30,
                          env: dict | None = None) -> dict:
        raise NotImplementedError
