"""Configuration loading with optional YAML support (falls back to JSON)."""
from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

from .errors import ConfigError


class Config(dict):
    """Dict subclass with attribute access and dotted-path get."""

    def __getattr__(self, key: str) -> Any:
        try:
            return self[key]
        except KeyError:
            raise AttributeError(key)

    def get_path(self, dotted: str, default: Any = None) -> Any:
        node: Any = self
        for part in dotted.split("."):
            if isinstance(node, dict) and part in node:
                node = node[part]
            else:
                return default
        return node


def _parse_text(text: str) -> dict:
    text = text.strip()
    if not text:
        return {}
    # try YAML (basic) then JSON
    try:
        import yaml  # type: ignore
        data = yaml.safe_load(text)
        return data if isinstance(data, dict) else {}
    except Exception:
        pass
    try:
        data = json.loads(text)
        return data if isinstance(data, dict) else {}
    except Exception as e:
        raise ConfigError(f"cannot parse config: {e}")


def load_config(path: str | os.PathLike | None = None) -> Config:
    """Load config from a YAML/JSON file, env var HK_CONFIG, or defaults."""
    if path is None:
        path = os.getenv("HK_CONFIG", "config.yaml")
    p = Path(path)
    if p.exists():
        return Config(_parse_text(p.read_text(encoding="utf-8")))
    return Config({})


def merge_config(base: dict, override: dict) -> Config:
    """Deep-merge two dicts (override wins)."""
    out = dict(base)
    for k, v in override.items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = merge_config(out[k], v)
        else:
            out[k] = v
    return Config(out)
