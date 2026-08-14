"""JSON-file-backed persistent memory."""
from __future__ import annotations

import json
import threading
from pathlib import Path
from typing import Any

from .base import MemoryStore


class FileMemoryStore(MemoryStore):
    def __init__(self, dir_path: str = "data/memory", **kw):
        self.dir = Path(dir_path)
        self.dir.mkdir(parents=True, exist_ok=True)
        self._lock = threading.RLock()

    def _file(self, scope: str) -> Path:
        return self.dir / f"{scope}.json"

    def _load(self, scope: str) -> dict:
        f = self._file(scope)
        if f.exists():
            return json.loads(f.read_text(encoding="utf-8"))
        return {}

    def _save(self, scope: str, data: dict):
        self._file(scope).write_text(json.dumps(data, ensure_ascii=False, indent=2),
                                     encoding="utf-8")

    def put(self, key, value, *, scope="session"):
        with self._lock:
            d = self._load(scope)
            d[key] = value
            self._save(scope, d)

    def get(self, key, *, scope="session"):
        return self._load(scope).get(key)

    def search(self, query, *, scope="session", limit=10):
        d = self._load(scope)
        q = query.lower()
        return [v for k, v in d.items() if q in str(v).lower()][:limit]

    def clear(self, *, scope="session"):
        self._file(scope).unlink(missing_ok=True)
