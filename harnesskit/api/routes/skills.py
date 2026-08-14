"""Skill listing."""
from __future__ import annotations

from fastapi import APIRouter

from ..deps import get_runtime

router = APIRouter(tags=["skills"])


@router.get("/skills")
async def list_skills():
    rt = get_runtime()
    return [
        {"name": s.name, "description": s.description, "tools": s.tools}
        for s in rt.skill_registry._skills.values()
    ]
