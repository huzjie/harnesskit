"""Fault-tolerant JSON helpers for parsing model output."""
from __future__ import annotations

import json
import re
from typing import Any


def extract_json(text: str) -> Any:
    """Extract the first valid JSON object/array from free-form text."""
    text = text.strip()
    # direct parse
    try:
        return json.loads(text)
    except Exception:
        pass
    # strip markdown fences
    fence = re.search(r"```(?:json)?\s*(.*?)```", text, re.DOTALL)
    if fence:
        try:
            return json.loads(fence.group(1))
        except Exception:
            pass
    # first balanced {...} or [...]
    for opener, closer in (("{", "}"), ("[", "]")):
        start = text.find(opener)
        if start < 0:
            continue
        depth = 0
        for i in range(start, len(text)):
            if text[i] == opener:
                depth += 1
            elif text[i] == closer:
                depth -= 1
                if depth == 0:
                    try:
                        return json.loads(text[start:i + 1])
                    except Exception:
                        break
    return None


def safe_parse(text: str, default: Any = None) -> Any:
    try:
        return extract_json(text) if extract_json(text) is not None else default
    except Exception:
        return default
