"""TogetherProvider — Together AI provider (OpenAI-compatible)."""
from __future__ import annotations

import os

from ..openai_compat import OpenAICompatProvider


class TogetherProvider(OpenAICompatProvider):
    name = "together"

    def __init__(self, api_key: str = "", model: str | None = None, **kw):
        super().__init__(
            base_url="https://api.together.xyz/v1",
            api_key=api_key or os.getenv("TOGETHER_API_KEY", ""),
            model=model or "meta-llama/Llama-3.3-70B-Instruct-Turbo",
            **kw,
        )
