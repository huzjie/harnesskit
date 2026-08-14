"""Local Ollama provider."""
from __future__ import annotations

import asyncio
import json
import urllib.request

from .base import Message, ModelProvider, ModelResponse, ToolCall
from ..utils.errors import ModelError


class OllamaProvider(ModelProvider):
    name = "ollama"

    def __init__(self, model: str = "qwen3", base_url: str = "http://localhost:11434",
                 timeout: float = 300.0, **kw):
        self.model = model
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    async def complete(self, messages, *, tools=None, temperature=0.7,
                       max_tokens=4096, stop=None, **kw) -> ModelResponse:
        payload = {
            "model": self.model,
            "messages": [{"role": m.role, "content": m.content} for m in messages],
            "stream": False,
            "options": {"temperature": temperature, "num_predict": max_tokens},
        }
        if tools:
            payload["tools"] = tools
        data = json.dumps(payload).encode()
        req = urllib.request.Request(f"{self.base_url}/api/chat", data=data, method="POST")
        req.add_header("Content-Type", "application/json")
        try:
            with await asyncio.to_thread(urllib.request.urlopen, req, self.timeout) as r:
                body = json.loads(r.read().decode())
        except Exception as e:
            raise ModelError(f"ollama request failed: {e}") from e

        msg = body.get("message", {})
        tool_calls = []
        for tc in msg.get("tool_calls") or []:
            fn = tc.get("function", {})
            try:
                args = json.loads(fn.get("arguments") or "{}")
            except Exception:
                args = {}
            tool_calls.append(ToolCall(id="", name=fn.get("name", ""), arguments=args))
        return ModelResponse(content=msg.get("content") or "", tool_calls=tool_calls, usage={})
