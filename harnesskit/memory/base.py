"""Memory backend contract."""
from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any


class MemoryStore(ABC):
    @abstractmethod
    def put(self, key: str, value: Any, *, scope: str = "session") -> None:
        raise NotImplementedError

    @abstractmethod
    def get(self, key: str, *, scope: str = "session") -> Any:
        raise NotImplementedError

    @abstractmethod
    def search(self, query: str, *, scope: str = "session", limit: int = 10) -> list[Any]:
        raise NotImplementedError

    @abstractmethod
    def clear(self, *, scope: str = "session") -> None:
        raise NotImplementedError
