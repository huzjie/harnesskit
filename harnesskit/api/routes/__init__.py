from .health import router as health_router
from .chat import router as chat_router
from .plugins import router as plugins_router
from .tools import router as tools_router
from .skills import router as skills_router
from .agents import router as agents_router

ALL_ROUTERS = [health_router, chat_router, plugins_router, tools_router,
               skills_router, agents_router]

__all__ = ["ALL_ROUTERS"]
