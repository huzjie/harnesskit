"""Fetch and extract text from a web page."""
from __future__ import annotations

import re
import urllib.request
from html.parser import HTMLParser

from ..base import Tool, ToolParam
from ...utils.errors import ToolError


class _TextExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []
        self._skip = 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "noscript"):
            self._skip += 1

    def handle_endtag(self, tag):
        if tag in ("script", "style", "noscript") and self._skip > 0:
            self._skip -= 1

    def handle_data(self, data):
        if self._skip == 0:
            self.parts.append(data.strip())

    def text(self) -> str:
        return " ".join(p for p in self.parts if p)


class WebFetchTool(Tool):
    name = "web_fetch"
    description = "Fetch a web page and return its main text content."
    params = [
        ToolParam("url", "string", "The URL to fetch", required=True),
        ToolParam("max_chars", "integer", "Max characters to return", default=8000),
    ]

    async def run(self, arguments, sandbox=None, **kw):
        url = arguments.get("url")
        max_chars = int(arguments.get("max_chars", 8000))
        if not url:
            raise ToolError("url is required")
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "harnesskit/0.1"})
            with urllib.request.urlopen(req, timeout=20) as r:
                raw = r.read(2_000_000)
        except Exception as e:
            raise ToolError(f"fetch failed: {e}") from e
        p = _TextExtractor()
        try:
            p.feed(raw.decode("utf-8", "replace"))
        except Exception:
            pass
        text = re.sub(r"\s+", " ", p.text()).strip()
        return text[:max_chars]
