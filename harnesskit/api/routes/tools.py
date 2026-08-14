"""Tool listing and direct invocation."""
from __future__ import annotations

from fastapi import APIRouter, HTTPException

from ..deps import get_runtime

router = APIRouter(tags=["tools"])


@router.get("/tools")
async def list_tools():
    rt = get_runtime()
    return [
        {"name": t.name, "description": t.description,
         "params": [p.__dict__ for p in t.params]}
        for t in rt.tool_registry._tools.values()
    ]


@router.post("/tools/{name}/run")
async def run_tool(name: str, arguments: dict):
    rt = get_runtime()
    tool = rt.tool_registry.get(name)
    if tool is None:
        raise HTTPException(status_code=404, detail=f"unknown tool {name}")
    try:
        out = await tool.run(arguments, sandbox=rt.sandbox)
        return {"name": name, "ok": True, "output": out}
    except Exception as e:
        return {"name": name, "ok": False, "output": str(e)}
