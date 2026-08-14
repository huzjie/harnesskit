"""Simple pub/sub event bus."""
from __future__ import annotations

from typing import Callable


class EventBus:
    def __init__(self):
        self._subs: dict[str, list[Callable]] = {}

    def on(self, event: str, handler: Callable):
        self._subs.setdefault(event, []).append(handler)

    def emit(self, event: str, payload=None):
        for h in self._subs.get(event, []):
            h(payload)

    def emit_all(self, payload=None):
        for handlers in self._subs.values():
            for h in handlers:
                h(payload)
