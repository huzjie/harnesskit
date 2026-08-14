"""Optional API-key authentication middleware."""
from __future__ import annotations

import os

from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import JSONResponse

_PUBLIC = ("/healthz", "/readyz", "/", "/docs", "/openapi.json")


class APIKeyAuth(BaseHTTPMiddleware):
    def __init__(self, app, api_key: str | None = None):
        super().__init__(app)
        self.api_key = api_key or os.getenv("HK_API_KEY", "")

    async def dispatch(self, request: Request, call_next):
        if not self.api_key or request.url.path in _PUBLIC:
            return await call_next(request)
        provided = request.headers.get("x-api-key") or request.headers.get("authorization", "").removeprefix("Bearer ")
        if provided != self.api_key:
            return JSONResponse({"detail": "unauthorized"}, status_code=401)
        return await call_next(request)
