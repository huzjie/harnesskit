"""Extractive summarizer (sentence scoring, no model needed)."""
from __future__ import annotations

import re

from ..base import Tool, ToolParam


class SummarizeTool(Tool):
    name = "summarize"
    description = "Extractive text summarization (top sentences by word frequency)."
    params = [
        ToolParam("text", "string", "Text to summarize", required=True),
        ToolParam("sentences", "integer", "Number of output sentences", default=3),
    ]

    async def run(self, arguments, sandbox=None, **kw):
        text = arguments.get("text", "")
        n = int(arguments.get("sentences", 3))
        sents = [s.strip() for s in re.split(r"(?<=[.!?。！？])\s+", text) if s.strip()]
        if len(sents) <= n:
            return " ".join(sents)
        freq = {}
        for w in re.findall(r"[\w\u4e00-\u9fff]+", text.lower()):
            freq[w] = freq.get(w, 0) + 1
        def score(s):
            return sum(freq.get(w, 0) for w in re.findall(r"[\w\u4e00-\u9fff]+", s.lower()))
        ranked = sorted(sents, key=score, reverse=True)[:n]
        # preserve original order
        order = {s: i for i, s in enumerate(sents)}
        return " ".join(sorted(ranked, key=lambda s: order[s]))
