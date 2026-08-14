"""OpenRouterProvider — OpenRouter provider (OpenAI-compatible)."""
from __future__ import annotations

import os

from ..openai_compat import OpenAICompatProvider


class OpenRouterProvider(OpenAICompatProvider):
    name = "openrouter"

    def __init__(self, api_key: str = "", model: str | None = None, **kw):
        super().__init__(
            base_url="https://openrouter.ai/api/v1",
            api_key=api_key or os.getenv("OPENROUTER_API_KEY", ""),
            model=model or "deepseek/deepseek-chat",
            **kw,
        )
