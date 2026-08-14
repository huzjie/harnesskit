"""Request logging middleware."""
from __future__ import annotations

import time

from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request

from ...utils.logging import get_logger

log = get_logger("harnesskit.api")


class RequestLogger(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        t0 = time.time()
        response = await call_next(request)
        log.info("%s %s -> %s (%.1fms)", request.method, request.url.path,
                 response.status_code, (time.time() - t0) * 1000)
        return response
