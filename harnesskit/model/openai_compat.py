"""OpenAI-compatible chat-completions provider.

Covers DeepSeek, Qwen/DashScope, Kimi/Moonshot, GLM/Zhipu, vLLM, GPT and any
server exposing /chat/completions. Uses stdlib urllib (async via to_thread) so
the core stays dependency-free; set HK_HTTP_BACKEND=httpx for better perf.
"""
from __future__ import annotations

import asyncio
import json
import os
import urllib.request

from .base import Message, ModelProvider, ModelResponse, ToolCall
from ..utils.errors import ModelError


def _http_json(url: str, payload: dict, headers: dict, timeout: float = 120.0) -> dict:
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data, method="POST")
    req.add_header("Content-Type", "application/json")
    for k, v in headers.items():
        req.add_header(k, v)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        body = resp.read().decode("utf-8")
        return json.loads(body)


class OpenAICompatProvider(ModelProvider):
    name = "openai-compat"

    def __init__(self, base_url: str, api_key: str, model: str,
                 timeout: float = 120.0, extra_headers: dict | None = None, **kw):
        self.base_url = (base_url or "https://api.openai.com/v1").rstrip("/")
        self.api_key = api_key or os.getenv("OPENAI_API_KEY", "")
        self.model = model
        self.timeout = timeout
        self.extra_headers = extra_headers or {}

    def _endpoint(self) -> str:
        if self.base_url.endswith("/chat/completions"):
            return self.base_url
        return f"{self.base_url}/chat/completions"

    def _headers(self) -> dict:
        h = {"Authorization": f"Bearer {self.api_key}"}
        h.update(self.extra_headers)
        return h

    async def complete(self, messages: list[Message], *, tools=None,
                       temperature=0.7, max_tokens=4096, stop=None, **kw) -> ModelResponse:
        payload = {
            "model": self.model,
            "messages": [m.to_dict() for m in messages],
            "temperature": temperature,
            "max_tokens": max_tokens,
            "stream": False,
        }
        if tools:
            payload["tools"] = tools
            payload["tool_choice"] = "auto"
        if stop:
            payload["stop"] = stop

        try:
            data = await asyncio.to_thread(
                _http_json, self._endpoint(), payload, self._headers(), self.timeout)
        except Exception as e:
            raise ModelError(f"openai-compat request failed: {e}") from e

        if "error" in data:
            raise ModelError(f"provider error: {data['error']}")

        choice = (data.get("choices") or [{}])[0]
        msg = choice.get("message", {})
        tool_calls = []
        for tc in msg.get("tool_calls") or []:
            fn = tc.get("function", {})
            try:
                args = json.loads(fn.get("arguments") or "{}")
            except Exception:
                args = {}
            tool_calls.append(ToolCall(id=tc.get("id", ""), name=fn.get("name", ""),
                                       arguments=args))

        usage = data.get("usage", {}) or {}
        return ModelResponse(
            content=msg.get("content") or "",
            tool_calls=tool_calls,
            usage={"prompt": usage.get("prompt_tokens", 0),
                   "completion": usage.get("completion_tokens", 0),
                   "total": usage.get("total_tokens", 0)},
            finish_reason=choice.get("finish_reason", "stop"),
            raw=data,
        )
