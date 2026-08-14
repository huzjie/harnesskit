"""Agent configuration listing."""
from __future__ import annotations

from fastapi import APIRouter

from ..deps import get_runtime

router = APIRouter(tags=["agents"])


@router.get("/agents/loops")
async def list_loops():
    return {"loops": ["react", "plan-execute", "autonomous"]}


@router.get("/agents/models")
async def list_models():
    rt = get_runtime()
    return [{"name": n, "provider": type(p).__name__}
            for n, p in rt.model_registry._providers.items()]
