"""Chat / agent-run endpoints (incl. OpenAI-compatible /v1/chat/completions)."""
from __future__ import annotations

import asyncio
import json
import time
import uuid

from fastapi import APIRouter
from fastapi.responses import StreamingResponse

from ..deps import get_runtime
from ..schemas import ChatRequest, AgentRunResult
from ...agent.base import AgentConfig

router = APIRouter(tags=["chat"])


@router.post("/chat", response_model=AgentRunResult)
async def chat(req: ChatRequest):
    rt = get_runtime()
    cfg = AgentConfig(
        name="api", loop=req.loop,
        system_prompt=req.system_prompt or rt.config.get_path("agent.system_prompt", "You are a helpful assistant."),
        tools=req.tools, max_steps=req.max_steps,
        temperature=req.temperature, max_tokens=req.max_tokens,
        extra=req.extra,
    )
    result = await rt.run_agent(cfg, req.task)
    return AgentRunResult(**result.to_dict())


@router.post("/agents/run", response_model=AgentRunResult)
async def run_agent(req: ChatRequest):
    return await chat(req)


@router.post("/v1/chat/completions")
async def openai_compat(req: dict):
    """Minimal OpenAI-compatible endpoint so the API can back generic SDKs."""
    rt = get_runtime()
    messages = req.get("messages", [])
    last_user = next((m.get("content", "") for m in reversed(messages)
                      if m.get("role") == "user"), "")
    cfg = AgentConfig(name="openai-compat", loop="react")
    result = await rt.run_agent(cfg, str(last_user))
    body = {
        "id": f"chatcmpl-{uuid.uuid4().hex[:24]}",
        "object": "chat.completion",
        "created": int(time.time()),
        "model": req.get("model", "harnesskit"),
        "choices": [{"index": 0, "message": {"role": "assistant", "content": result.answer},
                     "finish_reason": "stop"}],
        "usage": {"total_tokens": result.total_tokens},
    }
    return body
