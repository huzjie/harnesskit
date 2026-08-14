"""KimiProvider — Moonshot Kimi provider (OpenAI-compatible)."""
from __future__ import annotations

import os

from ..openai_compat import OpenAICompatProvider


class KimiProvider(OpenAICompatProvider):
    name = "kimi"

    def __init__(self, api_key: str = "", model: str | None = None, **kw):
        super().__init__(
            base_url="https://api.moonshot.cn/v1",
            api_key=api_key or os.getenv("MOONSHOT_API_KEY", ""),
            model=model or "moonshot-v1-8k",
            **kw,
        )
