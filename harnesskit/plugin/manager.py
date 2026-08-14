"""PluginManager — orchestrates register/load/unload/reload with dependency ordering."""
from __future__ import annotations

from typing import Any, Callable

from ..utils.errors import PluginError
from ..utils.logging import get_logger
from .dependency import topo_sort
from .lifecycle import PluginState
from .loader import load_entrypoint
from .registry import PluginRegistry
from .spec import PluginSpec

log = get_logger("harnesskit.plugin.manager")


class PluginManager:
    def __init__(self, registry: PluginRegistry | None = None):
        self.registry = registry or PluginRegistry()

    def register(self, spec: PluginSpec, factory: Callable | None = None) -> None:
        self.registry.register(spec, factory)

    def register_many(self, specs: list[PluginSpec]) -> None:
        for s in specs:
            self.register(s)

    def load(self, name: str, config: dict | None = None) -> Any:
        spec = self.registry.get_spec(name)
        if spec is None:
            raise PluginError(f"plugin '{name}' is not registered")
        self.registry.set_state(name, PluginState.LOADING)
        try:
            factory = self.registry._factories.get(name)
            if factory is not None:
                instance = factory(config or {})
            else:
                instance = load_entrypoint(spec.entrypoint)
                if callable(instance) and spec.entrypoint.count(":") == 1:
                    instance = instance(**(config or {}))
            self.registry.set_instance(name, instance, PluginState.ACTIVE)
            log.info("plugin loaded: %s", spec.id)
            return instance
        except Exception as e:
            self.registry.set_state(name, PluginState.ERROR)
            raise PluginError(f"failed to load plugin '{name}': {e}") from e

    def load_all(self, configs: dict[str, dict] | None = None) -> dict[str, Any]:
        configs = configs or {}
        ordered = topo_sort([self.registry.get_spec(n) for n in self.registry.names()])
        loaded: dict[str, Any] = {}
        for spec in ordered:
            loaded[spec.name] = self.load(spec.name, configs.get(spec.name))
        return loaded

    def unload(self, name: str) -> None:
        self.registry.remove(name)
        log.info("plugin unloaded: %s", name)

    def reload(self, name: str, config: dict | None = None) -> Any:
        self.unload(name)
        return self.load(name, config)

    def get(self, name: str) -> Any:
        inst = self.registry.get_instance(name)
        if inst is None:
            raise PluginError(f"plugin '{name}' is not loaded")
        return inst

    def list(self) -> list[dict]:
        return self.registry.snapshot()
