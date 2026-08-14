"""SQLite-backed persistent memory (stdlib sqlite3)."""
from __future__ import annotations

import json
import sqlite3
import threading
from pathlib import Path
from typing import Any

from .base import MemoryStore


class SqliteMemoryStore(MemoryStore):
    def __init__(self, db_path: str = "data/memory.db", **kw):
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._lock = threading.RLock()
        self._conn = sqlite3.connect(str(self.db_path), check_same_thread=False)
        self._conn.execute(
            "CREATE TABLE IF NOT EXISTS memory ("
            "scope TEXT, key TEXT, value TEXT, PRIMARY KEY (scope, key))")
        self._conn.commit()

    def put(self, key, value, *, scope="session"):
        with self._lock:
            self._conn.execute(
                "INSERT OR REPLACE INTO memory (scope, key, value) VALUES (?, ?, ?)",
                (scope, key, json.dumps(value, ensure_ascii=False)))
            self._conn.commit()

    def get(self, key, *, scope="session"):
        with self._lock:
            row = self._conn.execute(
                "SELECT value FROM memory WHERE scope=? AND key=?",
                (scope, key)).fetchone()
        return json.loads(row[0]) if row else None

    def search(self, query, *, scope="session", limit=10):
        with self._lock:
            rows = self._conn.execute(
                "SELECT value FROM memory WHERE scope=? AND value LIKE ? LIMIT ?",
                (scope, f"%{query}%", limit)).fetchall()
        return [json.loads(r[0]) for r in rows]

    def clear(self, *, scope="session"):
        with self._lock:
            self._conn.execute("DELETE FROM memory WHERE scope=?", (scope,))
            self._conn.commit()
