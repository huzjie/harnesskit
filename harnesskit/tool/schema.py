"""Convert Tool objects into OpenAI function-call and JSON schemas."""
from __future__ import annotations

from .base import Tool


def to_openai_function(tool: Tool) -> dict:
    return {
        "type": "function",
        "function": {
            "name": tool.name,
            "description": tool.description,
            "parameters": tool.to_schema(),
        },
    }


def to_json_schema(tool: Tool) -> dict:
    return tool.to_schema()
