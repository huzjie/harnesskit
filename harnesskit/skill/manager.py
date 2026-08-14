"""Load skills from a directory of markdown skill files."""
from __future__ import annotations

import json
from pathlib import Path

from .base import Skill, SkillRegistry
from ..utils.logging import get_logger

log = get_logger("harnesskit.skill")


class SkillManager:
    def __init__(self, registry: SkillRegistry | None = None):
        self.registry = registry or SkillRegistry()

    def load_dir(self, path: str | Path) -> int:
        root = Path(path)
        count = 0
        if not root.exists():
            return 0
        for f in root.rglob("*.md"):
            self._load_file(f)
            count += 1
        return count

    def _load_file(self, path: Path):
        text = path.read_text(encoding="utf-8")
        name = path.stem
        front = {}
        body = text
        if text.startswith("---"):
            parts = text.split("---", 2)
            if len(parts) >= 3:
                try:
                    front = json.loads(parts[1]) if parts[1].strip().startswith("{") else {}
                except Exception:
                    front = {}
                body = parts[2]
        self.registry.register(Skill(
            name=front.get("name", name),
            description=front.get("description", body.strip().split("\n")[0][:120]),
            instructions=body.strip(),
            tools=front.get("tools", []),
            metadata=front,
        ))
        log.info("skill loaded: %s", name)
