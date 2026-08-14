"""QwenProvider — Alibaba Qwen (DashScope) provider (OpenAI-compatible)."""
from __future__ import annotations

import os

from ..openai_compat import OpenAICompatProvider


class QwenProvider(OpenAICompatProvider):
    name = "qwen"

    def __init__(self, api_key: str = "", model: str | None = None, **kw):
        super().__init__(
            base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
            api_key=api_key or os.getenv("DASHSCOPE_API_KEY", ""),
            model=model or "qwen-plus",
            **kw,
        )
