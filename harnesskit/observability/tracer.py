"""Minimal span tracer for agent/tool/model calls."""
from __future__ import annotations

import time
from dataclasses import dataclass, field
from typing import Any


@dataclass
class Span:
    name: str
    started_ms: float
    ended_ms: float | None = None
    attrs: dict[str, Any] = field(default_factory=dict)

    def duration_ms(self) -> float:
        return (self.ended_ms or time.time() * 1000) - self.started_ms


class Tracer:
    def __init__(self):
        self.spans: list[Span] = []
        self._stack: list[Span] = []

    def start(self, name: str, **attrs) -> Span:
        s = Span(name, time.time() * 1000, attrs=attrs)
        self.spans.append(s)
        self._stack.append(s)
        return s

    def end(self, span: Span) -> Span:
        span.ended_ms = time.time() * 1000
        if self._stack and self._stack[-1] is span:
            self._stack.pop()
        return span

    def to_dict(self) -> list[dict]:
        return [{"name": s.name, "duration_ms": s.duration_ms(),
                 "attrs": s.attrs} for s in self.spans]
