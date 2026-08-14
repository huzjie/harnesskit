"""VLLMProvider — self-hosted vLLM provider (OpenAI-compatible)."""
from __future__ import annotations

import os

from ..openai_compat import OpenAICompatProvider


class VLLMProvider(OpenAICompatProvider):
    name = "vllm"

    def __init__(self, api_key: str = "", model: str | None = None, **kw):
        super().__init__(
            base_url="http://localhost:8000/v1",
            api_key=api_key or os.getenv("VLLM_API_KEY", ""),
            model=model or "default",
            **kw,
        )
