"""harnesskit - a plugin-first AI agent runtime.

"Everything is a plugin": models, tools, skills, memory backends, sandboxes,
agent loops and even the UI are hot-swappable plugins. Ships a zero-dependency
stdlib core (mock/offline mode) with optional integrations for real providers.
"""
from .version import __version__

__all__ = ["__version__"]
