"""Google Gemini provider (generateContent)."""
from __future__ import annotations

import asyncio
import json
import os
import urllib.request

from .base import Message, ModelProvider, ModelResponse, ToolCall
from ..utils.errors import ModelError


class GeminiProvider(ModelProvider):
    name = "gemini"

    def __init__(self, api_key: str, model: str = "gemini-2.5-flash",
                 timeout: float = 120.0, **kw):
        self.api_key = api_key or os.getenv("GEMINI_API_KEY", "")
        self.model = model
        self.timeout = timeout

    async def complete(self, messages, *, tools=None, temperature=0.7,
                       max_tokens=4096, stop=None, **kw) -> ModelResponse:
        url = (f"https://generativelanguage.googleapis.com/v1beta/models/"
               f"{self.model}:generateContent?key={self.api_key}")
        contents = []
        system = ""
        for m in messages:
            if m.role == "system":
                system += m.content + "\n"
            elif m.role in ("user", "assistant"):
                contents.append({"role": "model" if m.role == "assistant" else "user",
                                 "parts": [{"text": m.content}]})
        payload = {
            "systemInstruction": {"parts": [{"text": system}]},
            "contents": contents,
            "generationConfig": {"temperature": temperature,
                                 "maxOutputTokens": max_tokens},
        }
        data = json.dumps(payload).encode()
        req = urllib.request.Request(url, data=data, method="POST")
        req.add_header("Content-Type", "application/json")
        try:
            with await asyncio.to_thread(urllib.request.urlopen, req, self.timeout) as r:
                body = json.loads(r.read().decode())
        except Exception as e:
            raise ModelError(f"gemini request failed: {e}") from e

        text = "".join(p.get("text", "") for c in body.get("candidates", [])
                       for p in c.get("content", {}).get("parts", []))
        return ModelResponse(content=text, usage={})
