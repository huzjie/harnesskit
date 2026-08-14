"""Plugin specification model — the contract every plugin implements."""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any


class PluginKind(str, Enum):
    MODEL = "model"            # a ModelProvider
    TOOL = "tool"              # a Tool or ToolPack
    SKILL = "skill"            # a Skill bundle
    LOOP = "loop"              # an AgentLoop strategy
    MEMORY = "memory"          # a Memory backend
    SANDBOX = "sandbox"        # an execution Sandbox
    PROVIDER = "provider"      # a generic provider (filesystem, search, ...)
    HOOK = "hook"              # lifecycle hooks / middleware


@dataclass
class PluginSpec:
    name: str
    version: str
    kind: str
    entrypoint: str                       # "pkg.module:Object"
    description: str = ""
    dependencies: list[str] = field(default_factory=list)
    config_schema: dict[str, Any] = field(default_factory=dict)
    metadata: dict[str, Any] = field(default_factory=dict)

    @property
    def id(self) -> str:
        return f"{self.name}@{self.version}"

    def to_dict(self) -> dict:
        return {
            "name": self.name, "version": self.version, "kind": self.kind,
            "entrypoint": self.entrypoint, "description": self.description,
            "dependencies": self.dependencies,
            "config_schema": self.config_schema, "metadata": self.metadata,
        }

    @classmethod
    def from_dict(cls, d: dict) -> "PluginSpec":
        return cls(
            name=d["name"], version=d.get("version", "0.0.0"), kind=d.get("kind", ""),
            entrypoint=d.get("entrypoint", ""), description=d.get("description", ""),
            dependencies=d.get("dependencies", []),
            config_schema=d.get("config_schema", {}), metadata=d.get("metadata", {}),
        )
