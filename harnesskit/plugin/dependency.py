"""Dependency resolution via Kahn's topological sort."""
from __future__ import annotations

from .spec import PluginSpec
from ..utils.errors import PluginError


def topo_sort(specs: list[PluginSpec]) -> list[PluginSpec]:
    """Order specs so dependencies come first. Raises on missing dep or cycle."""
    by_name = {s.name: s for s in specs}
    indeg = {s.name: 0 for s in specs}
    dependents: dict[str, list[str]] = {s.name: [] for s in specs}

    for s in specs:
        for dep in s.dependencies:
            if dep not in by_name:
                raise PluginError(f"plugin '{s.name}' depends on missing plugin '{dep}'")
            indeg[s.name] += 1
            dependents[dep].append(s.name)

    queue = [n for n, d in indeg.items() if d == 0]
    order: list[PluginSpec] = []
    while queue:
        n = queue.pop(0)
        order.append(by_name[n])
        for m in dependents[n]:
            indeg[m] -= 1
            if indeg[m] == 0:
                queue.append(m)

    if len(order) != len(specs):
        cyclic = [n for n, d in indeg.items() if d > 0]
        raise PluginError(f"plugin dependency cycle detected: {cyclic}")
    return order
