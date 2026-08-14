"""GroqProvider — Groq provider (OpenAI-compatible)."""
from __future__ import annotations

import os

from ..openai_compat import OpenAICompatProvider


class GroqProvider(OpenAICompatProvider):
    name = "groq"

    def __init__(self, api_key: str = "", model: str | None = None, **kw):
        super().__init__(
            base_url="https://api.groq.com/openai/v1",
            api_key=api_key or os.getenv("GROQ_API_KEY", ""),
            model=model or "llama-3.3-70b-versatile",
            **kw,
        )
