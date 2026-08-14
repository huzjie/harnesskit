"""Retry decorators with exponential backoff."""
from __future__ import annotations

import asyncio
import time
from functools import wraps


def retry(times: int = 3, backoff: float = 2.0, exceptions=(Exception,)):
    def deco(fn):
        @wraps(fn)
        def wrapper(*a, **k):
            last = None
            for i in range(times):
                try:
                    return fn(*a, **k)
                except exceptions as e:
                    last = e
                    time.sleep(backoff ** i)
            raise last
        return wrapper
    return deco


def async_retry(times: int = 3, backoff: float = 2.0, exceptions=(Exception,)):
    def deco(fn):
        @wraps(fn)
        async def wrapper(*a, **k):
            last = None
            for i in range(times):
                try:
                    return await fn(*a, **k)
                except exceptions as e:
                    last = e
                    await asyncio.sleep(backoff ** i)
            raise last
        return wrapper
    return deco
