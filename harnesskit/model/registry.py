"""Registry of model providers, keyed by a user-facing name."""
from __future__ import annotations

from .base import ModelProvider
from ..utils.errors import ModelError


class ModelRegistry:
    def __init__(self):
        self._providers: dict[str, ModelProvider] = {}

    def register(self, name: str, provider: ModelProvider) -> None:
        self._providers[name] = provider

    def get(self, name: str) -> ModelProvider:
        if name not in self._providers:
            raise ModelError(f"unknown model provider '{name}'")
        return self._providers[name]

    def names(self) -> list[str]:
        return list(self._providers.keys())

    def __contains__(self, name: str) -> bool:
        return name in self._providers
