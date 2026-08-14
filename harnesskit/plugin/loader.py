"""Load a Python object from an "pkg.module:attr" entrypoint string."""
from __future__ import annotations

import importlib
import sys
from typing import Any

from ..utils.errors import PluginError


def load_entrypoint(entrypoint: str) -> Any:
    if ":" in entrypoint:
        module_name, attr = entrypoint.rsplit(":", 1)
    else:
        module_name, attr = entrypoint, None
    try:
        module = importlib.import_module(module_name)
    except Exception as e:
        raise PluginError(f"cannot import '{module_name}': {e}") from e
    if attr is None:
        return module
    try:
        return getattr(module, attr)
    except AttributeError as e:
        raise PluginError(f"module '{module_name}' has no attribute '{attr}'") from e


def import_any(module_name: str):
    try:
        return importlib.import_module(module_name)
    except ImportError:
        return None
