"""Read a CSV file from the workspace."""
from __future__ import annotations

import csv
import io

from ..base import Tool, ToolParam
from ...utils.errors import ToolError


class CsvTool(Tool):
    name = "csv_read"
    description = "Read a CSV file (path within workspace) and return rows."
    params = [
        ToolParam("path", "string", "CSV file path in workspace", required=True),
        ToolParam("limit", "integer", "max rows", default=100),
    ]

    async def run(self, arguments, sandbox=None, **kw):
        from ...fs.workspace import Workspace
        ws = Workspace(getattr(sandbox, "workspace", ".") or ".")
        text = ws.read(arguments.get("path", ""))
        rows = list(csv.reader(io.StringIO(text)))
        return {"header": rows[0] if rows else [], "rows": rows[1:arguments.get("limit", 100) + 1]}
