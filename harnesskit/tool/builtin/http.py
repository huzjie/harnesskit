"""Generic HTTP request tool (GET/POST with JSON)."""
from __future__ import annotations

import json
import urllib.request

from ..base import Tool, ToolParam
from ...utils.errors import ToolError


class HttpRequestTool(Tool):
    name = "http_request"
    description = "Send an HTTP request and return status/body."
    params = [
        ToolParam("url", "string", "Request URL", required=True),
        ToolParam("method", "string", "HTTP method", enum=["GET", "POST", "PUT", "DELETE"], default="GET"),
        ToolParam("body", "object", "JSON body for POST/PUT"),
        ToolParam("headers", "object", "Request headers"),
    ]

    async def run(self, arguments, sandbox=None, **kw):
        url = arguments.get("url")
        method = arguments.get("method", "GET").upper()
        if not url:
            raise ToolError("url is required")
        data = None
        headers = dict(arguments.get("headers") or {})
        body = arguments.get("body")
        if body is not None:
            data = json.dumps(body).encode("utf-8")
            headers.setdefault("Content-Type", "application/json")
        req = urllib.request.Request(url, data=data, method=method)
        for k, v in headers.items():
            req.add_header(k, v)
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                text = r.read(200_000).decode("utf-8", "replace")
                return {"status": r.status, "body": text[:10000]}
        except Exception as e:
            raise ToolError(f"http request failed: {e}") from e
