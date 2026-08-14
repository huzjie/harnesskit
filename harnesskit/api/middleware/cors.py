"""CORS setup helper."""
from __future__ import annotations


def setup_cors(app, allow_origins=None):
    try:
        from starlette.middleware.cors import CORSMiddleware
    except ImportError:
        return
    app.add_middleware(
        CORSMiddleware,
        allow_origins=allow_origins or ["*"],
        allow_credentials=False,
        allow_methods=["*"],
        allow_headers=["*"],
    )
