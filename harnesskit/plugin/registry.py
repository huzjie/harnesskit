"""Thread-safe plugin registry keyed by plugin name."""
from __future__ import annotations

import threading
from typing import Any, Callable

from .spec import PluginSpec
from .lifecycle import PluginState


class PluginRegistry:
    def __init__(self):
        self._lock = threading.RLock()
        self._specs: dict[str, PluginSpec] = {}
        self._instances: dict[str, Any] = {}
        self._factories: dict[str, Callable] = {}
        self._state: dict[str, PluginState] = {}

    def register(self, spec: PluginSpec, factory: Callable | None = None) -> None:
        with self._lock:
            self._specs[spec.name] = spec
            if factory is not None:
                self._factories[spec.name] = factory
            self._state[spec.name] = PluginState.REGISTERED

    def get_spec(self, name: str) -> PluginSpec | None:
        return self._specs.get(name)

    def set_instance(self, name: str, instance: Any, state: PluginState) -> None:
        with self._lock:
            self._instances[name] = instance
            self._state[name] = state

    def get_instance(self, name: str) -> Any:
        return self._instances.get(name)

    def set_state(self, name: str, state: PluginState) -> None:
        with self._lock:
            self._state[name] = state

    def get_state(self, name: str) -> PluginState:
        return self._state.get(name, PluginState.UNLOADED)

    def remove(self, name: str) -> None:
        with self._lock:
            self._instances.pop(name, None)
            self._specs.pop(name, None)
            self._factories.pop(name, None)
            self._state[name] = PluginState.UNLOADED

    def names(self) -> list[str]:
        return list(self._specs.keys())

    def snapshot(self) -> list[dict]:
        with self._lock:
            out = []
            for name, spec in self._specs.items():
                out.append({
                    **spec.to_dict(),
                    "state": self._state.get(name, PluginState.REGISTERED).value,
                    "loaded": name in self._instances,
                })
            return out
