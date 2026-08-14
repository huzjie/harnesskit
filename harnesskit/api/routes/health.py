"""Health and readiness endpoints."""
from __future__ import annotations

from fastapi import APIRouter

from ..deps import get_runtime
from ..schemas import HealthResponse
from ...version import __version__

router = APIRouter(tags=["health"])


@router.get("/healthz", response_model=HealthResponse)
async def healthz():
    rt = get_runtime()
    return HealthResponse(
        status="ok", version=__version__,
        models=rt.model_registry.names(),
        tools=rt.tool_registry.names(),
        plugins=len(rt.plugin_manager.list()),
    )


@router.get("/readyz")
async def readyz():
    return {"status": "ready"}


@router.get("/")
async def root():
    return {"name": "harnesskit", "version": __version__,
            "docs": "/docs", "health": "/healthz"}
