"""Anthropic Messages API provider."""
from __future__ import annotations

import asyncio
import json
import os
import urllib.request

from .base import Message, ModelProvider, ModelResponse, ToolCall
from ..utils.errors import ModelError


class AnthropicProvider(ModelProvider):
    name = "anthropic"

    def __init__(self, api_key: str, model: str = "claude-sonnet-4-5",
                 timeout: float = 120.0, **kw):
        self.api_key = api_key or os.getenv("ANTHROPIC_API_KEY", "")
        self.model = model
        self.timeout = timeout

    async def complete(self, messages, *, tools=None, temperature=0.7,
                       max_tokens=4096, stop=None, **kw) -> ModelResponse:
        system = "\n".join(m.content for m in messages if m.role == "system")
        turns = [m for m in messages if m.role in ("user", "assistant")]
        payload = {
            "model": self.model, "max_tokens": max_tokens,
            "temperature": temperature, "system": system,
            "messages": [{"role": m.role, "content": m.content} for m in turns],
        }
        if tools:
            payload["tools"] = [
                {"name": t["function"]["name"], "description": t["function"].get("description", ""),
                 "input_schema": t["function"].get("parameters", {})}
                for t in tools
            ]

        data = json.dumps(payload).encode()
        req = urllib.request.Request("https://api.anthropic.com/v1/messages",
                                     data=data, method="POST")
        req.add_header("Content-Type", "application/json")
        req.add_header("x-api-key", self.api_key)
        req.add_header("anthropic-version", "2023-06-01")
        try:
            with await asyncio.to_thread(urllib.request.urlopen, req, self.timeout) as r:
                body = json.loads(r.read().decode())
        except Exception as e:
            raise ModelError(f"anthropic request failed: {e}") from e

        text = "".join(b.get("text", "") for b in body.get("content", []) if b.get("type") == "text")
        tool_calls = []
        for b in body.get("content", []):
            if b.get("type") == "tool_use":
                tool_calls.append(ToolCall(id=b.get("id", ""), name=b.get("name", ""),
                                           arguments=b.get("input", {})))
        return ModelResponse(
            content=text, tool_calls=tool_calls,
            usage={"prompt": body.get("usage", {}).get("input_tokens", 0),
                   "completion": body.get("usage", {}).get("output_tokens", 0),
                   "total": body.get("usage", {}).get("input_tokens", 0) +
                            body.get("usage", {}).get("output_tokens", 0)},
        )
