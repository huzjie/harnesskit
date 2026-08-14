"""Typed result models for the SDK."""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class AgentRunResult:
    ok: bool
    answer: str
    steps: list[dict[str, Any]] = field(default_factory=list)
    total_tokens: int = 0
    elapsed_ms: float = 0.0
    error: str | None = None

    @classmethod
    def from_dict(cls, d: dict) -> "AgentRunResult":
        return cls(
            ok=d.get("ok", False), answer=d.get("answer", ""),
            steps=d.get("steps", []), total_tokens=d.get("total_tokens", 0),
            elapsed_ms=d.get("elapsed_ms", 0.0), error=d.get("error"),
        )
