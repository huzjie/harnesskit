"""In-process session memory (per-agent, non-persistent)."""
from __future__ import annotations

from typing import Any

from .base import MemoryStore


class SessionMemory(MemoryStore):
    def __init__(self):
        self._scopes: dict[str, dict] = {}

    def _s(self, scope: str) -> dict:
        return self._scopes.setdefault(scope, {})

    def put(self, key, value, *, scope="session"):
        self._s(scope)[key] = value

    def get(self, key, *, scope="session"):
        return self._s(scope).get(key)

    def search(self, query, *, scope="session", limit=10):
        q = query.lower()
        return [v for k, v in self._s(scope).items() if q in str(v).lower()][:limit]

    def clear(self, *, scope="session"):
        self._scopes.pop(scope, None)
