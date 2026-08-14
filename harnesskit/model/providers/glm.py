"""GLMProvider — Zhipu GLM provider (OpenAI-compatible)."""
from __future__ import annotations

import os

from ..openai_compat import OpenAICompatProvider


class GLMProvider(OpenAICompatProvider):
    name = "glm"

    def __init__(self, api_key: str = "", model: str | None = None, **kw):
        super().__init__(
            base_url="https://open.bigmodel.cn/api/paas/v4",
            api_key=api_key or os.getenv("ZHIPU_API_KEY", ""),
            model=model or "glm-4-plus",
            **kw,
        )
