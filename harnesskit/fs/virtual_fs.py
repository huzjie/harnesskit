"""In-memory virtual filesystem for sandboxed, throwaway workspaces."""
from __future__ import annotations

from pathlib import PurePosixPath


class VirtualFS:
    def __init__(self):
        self._files: dict[str, str] = {}
        self._dirs: set[str] = {"/"}

    def _norm(self, path: str) -> str:
        return str(PurePosixPath(path))

    def write(self, path: str, content: str):
        p = self._norm("/" + path.lstrip("/"))
        parent = str(PurePosixPath(p).parent)
        self._dirs.add(parent)
        self._files[p] = content

    def read(self, path: str) -> str:
        p = self._norm("/" + path.lstrip("/"))
        if p not in self._files:
            raise FileNotFoundError(path)
        return self._files[p]

    def exists(self, path: str) -> bool:
        p = self._norm("/" + path.lstrip("/"))
        return p in self._files or p in self._dirs

    def list(self, path: str = "/") -> list[str]:
        p = self._norm("/" + path.lstrip("/"))
        prefix = "" if p == "/" else p + "/"
        out = set()
        for f in self._files:
            if f.startswith(prefix) and "/" not in f[len(prefix):]:
                out.add(f[len(prefix):])
        for d in self._dirs:
            if d.startswith(prefix) and d != p and "/" not in d[len(prefix):]:
                out.add(d[len(prefix):] + "/")
        return sorted(out)

    def tree(self, path: str = "/") -> str:
        lines = []
        for d in sorted(self._dirs):
            if d.startswith(path) or path == "/":
                lines.append(d if d != "/" else "/")
        for f in sorted(self._files):
            lines.append(f"  {f}")
        return "\n".join(lines)
