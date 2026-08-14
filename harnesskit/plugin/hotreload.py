"""Filesystem-watch based hot reload for directory plugins."""
from __future__ import annotations

import threading
import time
from pathlib import Path

from ..utils.logging import get_logger

log = get_logger("harnesskit.plugin.hotreload")


class HotReloader:
    """Polls a directory mtime and calls a callback when it changes."""

    def __init__(self, paths: list[Path], on_change, interval: float = 2.0):
        self._paths = paths
        self._on_change = on_change
        self._interval = interval
        self._stop = threading.Event()
        self._thread: threading.Thread | None = None
        self._snapshot = self._fingerprint()

    def _fingerprint(self) -> dict:
        fp = {}
        for p in self._paths:
            if p.is_dir():
                for f in p.rglob("*"):
                    if f.is_file():
                        fp[str(f)] = f.stat().st_mtime_ns
        return fp

    def start(self):
        if self._thread and self._thread.is_alive():
            return
        self._thread = threading.Thread(target=self._run, daemon=True, name="hk-hotreload")
        self._thread.start()

    def _run(self):
        log.info("hot reload watcher started")
        while not self._stop.wait(self._interval):
            new = self._fingerprint()
            if new != self._snapshot:
                self._snapshot = new
                try:
                    self._on_change()
                except Exception as e:
                    log.error("hot reload callback failed: %s", e)

    def stop(self):
        self._stop.set()
        if self._thread:
            self._thread.join(timeout=self._interval + 0.5)
