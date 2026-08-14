"""Plugin listing / load / reload."""
from __future__ import annotations

from fastapi import APIRouter, HTTPException

from ..deps import get_runtime

router = APIRouter(tags=["plugins"])


@router.get("/plugins")
async def list_plugins():
    return get_runtime().plugin_manager.list()


@router.post("/plugins/{name}/load")
async def load_plugin(name: str):
    try:
        inst = get_runtime().plugin_manager.load(name)
        return {"status": "loaded", "name": name, "type": type(inst).__name__}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e)) from e


@router.post("/plugins/{name}/reload")
async def reload_plugin(name: str):
    try:
        inst = get_runtime().plugin_manager.reload(name)
        return {"status": "reloaded", "name": name, "type": type(inst).__name__}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e)) from e
