"""Pydantic request/response models for the control plane."""
from __future__ import annotations

from typing import Any, Optional

try:
    from pydantic import BaseModel, Field
except Exception:  # pragma: no cover - FastAPI requires pydantic anyway
    class BaseModel:  # type: ignore
        def __init__(self, **kw):
            for k, v in kw.items():
                setattr(self, k, v)

    def Field(*a, **k):  # type: ignore
        return None


class ChatRequest(BaseModel):
    task: str
    loop: str = "react"
    system_prompt: Optional[str] = None
    tools: list[str] = []
    max_steps: int = 12
    temperature: float = 0.7
    max_tokens: int = 4096
    stream: bool = False
    extra: dict[str, Any] = {}


class AgentRunResult(BaseModel):
    ok: bool
    answer: str
    steps: list[dict[str, Any]] = []
    total_tokens: int = 0
    elapsed_ms: float = 0.0
    error: Optional[str] = None


class PluginInfo(BaseModel):
    name: str
    version: str
    kind: str
    description: str = ""
    state: str = "registered"
    loaded: bool = False


class ToolInfo(BaseModel):
    name: str
    description: str = ""
    params: list[dict[str, Any]] = []


class ModelInfo(BaseModel):
    name: str
    provider: str = ""
    model: str = ""


class HealthResponse(BaseModel):
    status: str
    version: str
    models: list[str] = []
    tools: list[str] = []
    plugins: int = 0
