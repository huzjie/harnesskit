"""Shared runtime dependency (single Runtime instance per process)."""
from __future__ import annotations

from ..runtime import Runtime

_runtime: Runtime | None = None


def set_runtime(rt: Runtime) -> None:
    global _runtime
    _runtime = rt


def get_runtime() -> Runtime:
    if _runtime is None:
        raise RuntimeError("runtime not initialized")
    return _runtime
