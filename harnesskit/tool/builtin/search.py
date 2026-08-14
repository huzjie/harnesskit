"""DuckDuckGo Instant Answer search (no API key)."""
from __future__ import annotations

import json
import urllib.parse
import urllib.request

from ..base import Tool, ToolParam
from ...utils.errors import ToolError


class SearchTool(Tool):
    name = "web_search"
    description = "Search the web using DuckDuckGo and return result snippets."
    params = [
        ToolParam("query", "string", "Search query", required=True),
        ToolParam("max_results", "integer", "Max results", default=5),
    ]

    async def run(self, arguments, sandbox=None, **kw):
        q = arguments.get("query")
        if not q:
            raise ToolError("query is required")
        url = "https://api.duckduckgo.com/?" + urllib.parse.urlencode({
            "q": q, "format": "json", "no_html": 1, "skip_disambig": 1})
        req = urllib.request.Request(url, headers={"User-Agent": "harnesskit/0.1"})
        try:
            with urllib.request.urlopen(req, timeout=15) as r:
                data = json.loads(r.read().decode("utf-8", "replace"))
        except Exception as e:
            raise ToolError(f"search failed: {e}") from e
        results = []
        for t in data.get("RelatedTopics", [])[:arguments.get("max_results", 5)]:
            if isinstance(t, dict) and t.get("Text"):
                results.append({"title": t.get("FirstURL", ""), "snippet": t["Text"]})
        if data.get("AbstractText"):
            results.insert(0, {"title": data.get("AbstractURL", ""),
                               "snippet": data["AbstractText"]})
        return results
