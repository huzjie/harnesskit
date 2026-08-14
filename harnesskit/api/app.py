"""FastAPI application factory."""
from __future__ import annotations

from fastapi import FastAPI

from ..version import __version__
from .deps import set_runtime
from .middleware import APIKeyAuth, RequestLogger, setup_cors
from .routes import ALL_ROUTERS


def create_app(runtime=None, *, title: str = "harnesskit API",
               api_key: str | None = None, cors_origins=None) -> FastAPI:
    if runtime is not None:
        set_runtime(runtime)
    app = FastAPI(title=title, version=__version__,
                  description="Plugin-first AI agent runtime control plane.")
    app.add_middleware(RequestLogger)
    setup_cors(app, cors_origins)
    if api_key:
        app.add_middleware(APIKeyAuth, api_key=api_key)
    for r in ALL_ROUTERS:
        app.include_router(r)
    return app
