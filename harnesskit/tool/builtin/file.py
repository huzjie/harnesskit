"""Safe filesystem read/write within a workspace root."""
from __future__ import annotations

from pathlib import Path

from ..base import Tool, ToolParam
from ...utils.errors import ToolError


class FileTool(Tool):
    name = "file"
    description = "Read or write a file under the agent workspace."
    params = [
        ToolParam("action", "string", "read|write|list", enum=["read", "write", "list"], required=True),
        ToolParam("path", "string", "Relative path within workspace", required=True),
        ToolParam("content", "string", "Content to write (for write action)"),
    ]

    def _root(self, sandbox) -> Path:
        root = getattr(sandbox, "workspace", None) if sandbox else None
        return Path(root) if root else Path.cwd()

    async def run(self, arguments, sandbox=None, **kw):
        action = arguments.get("action")
        rel = arguments.get("path", "")
        root = self._root(sandbox)
        target = (root / rel).resolve()
        if not str(target).startswith(str(root.resolve())):
            raise ToolError("path escapes workspace")
        if action == "read":
            if not target.exists():
                raise ToolError(f"not found: {rel}")
            return target.read_text(encoding="utf-8", errors="replace")
        if action == "write":
            content = arguments.get("content", "")
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding="utf-8")
            return f"wrote {len(content)} bytes to {rel}"
        if action == "list":
            if not target.exists():
                raise ToolError(f"not found: {rel}")
            if target.is_file():
                return [target.name]
            return sorted(p.name for p in target.iterdir())
        raise ToolError(f"unknown action: {action}")
