"""Discover plugins from Python entry points and local directories."""
from __future__ import annotations

import importlib.metadata
import json
from pathlib import Path

from .spec import PluginSpec

ENTRY_GROUP = "harnesskit.plugins"
_MANIFEST = "plugin.json"


def discover_entry_points(group: str = ENTRY_GROUP) -> list[PluginSpec]:
    specs: list[PluginSpec] = []
    try:
        eps = importlib.metadata.entry_points()
        if hasattr(eps, "select"):
            eps = eps.select(group=group)
        else:
            eps = eps.get(group, [])
        for ep in eps:
            specs.append(PluginSpec(
                name=ep.name, version="0.0.0", kind="plugin",
                entrypoint=f"{ep.module}:{ep.attr}" if ep.attr else ep.value,
                metadata={"source": "entry-point"},
            ))
    except Exception:
        pass
    return specs


def discover_directory(path: str | Path) -> list[PluginSpec]:
    root = Path(path)
    specs: list[PluginSpec] = []
    if not root.exists():
        return specs
    for manifest in root.rglob(_MANIFEST):
        try:
            data = json.loads(manifest.read_text(encoding="utf-8"))
            if isinstance(data, list):
                specs.extend(PluginSpec.from_dict(d) for d in data)
            else:
                specs.append(PluginSpec.from_dict(data))
        except Exception:
            continue
    return specs
