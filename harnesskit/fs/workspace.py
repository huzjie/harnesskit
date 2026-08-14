"""Agent workspace rooted at a directory with safety guards."""
from __future__ import annotations

from pathlib import Path

from ..utils.errors import SandboxError


class Workspace:
    def __init__(self, root: str | Path):
        self.root = Path(root).resolve()
        self.root.mkdir(parents=True, exist_ok=True)

    def resolve(self, rel: str) -> Path:
        p = (self.root / rel).resolve()
        if not str(p).startswith(str(self.root)):
            raise SandboxError(f"path escapes workspace: {rel}")
        return p

    def read(self, rel: str) -> str:
        return self.resolve(rel).read_text(encoding="utf-8", errors="replace")

    def write(self, rel: str, content: str) -> int:
        p = self.resolve(rel)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content, encoding="utf-8")
        return len(content)

    def exists(self, rel: str) -> bool:
        return self.resolve(rel).exists()

    def list(self, rel: str = ".") -> list[str]:
        p = self.resolve(rel)
        if p.is_file():
            return [p.name]
        return sorted(x.name for x in p.iterdir())
