"""harnesskit CLI — run, serve, doctor, and introspection commands."""
from __future__ import annotations

import argparse
import asyncio
import json
import sys

from ..utils.config import load_config
from ..utils.logging import setup_logging
from ..version import __version__


def _build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="harnesskit",
                                description="Plugin-first AI agent runtime.")
    p.add_argument("--config", default=None, help="path to config.yaml")
    p.add_argument("--version", action="version", version=f"harnesskit {__version__}")
    sub = p.add_subparsers(dest="command")

    run = sub.add_parser("run", help="run an agent on a task")
    run.add_argument("task")
    run.add_argument("--loop", default="react", choices=["react", "plan-execute", "autonomous"])
    run.add_argument("--model", default=None)
    run.add_argument("--max-steps", type=int, default=12)

    sub.add_parser("doctor", help="verify environment")
    sub.add_parser("models", help="list models")
    sub.add_parser("tools", help="list tools")
    sub.add_parser("plugins", help="list plugins")
    sub.add_parser("skills", help="list skills")

    serve = sub.add_parser("serve", help="start the FastAPI control plane")
    serve.add_argument("--host", default="0.0.0.0")
    serve.add_argument("--port", type=int, default=8000)
    serve.add_argument("--api-key", default=None)

    chat = sub.add_parser("chat", help="interactive chat with the default model")
    chat.add_argument("--model", default=None)
    return p


def _runtime(config):
    from ..runtime import Runtime
    return Runtime(config)


def main(argv=None) -> int:
    args = _build_parser().parse_args(argv)
    setup_logging()
    if not args.command:
        _build_parser().print_help()
        return 0

    config = load_config(args.config)

    if args.command == "doctor":
        return _doctor()
    if args.command in ("models", "tools", "plugins", "skills"):
        return _introspect(args.command, config)
    if args.command == "run":
        return asyncio.run(_run(args, config))
    if args.command == "chat":
        return asyncio.run(_chat(args, config))
    if args.command == "serve":
        return _serve(args, config)
    return 0


def _doctor() -> int:
    print(f"harnesskit {__version__}")
    import platform
    print(f"python: {platform.python_version()} on {platform.system()}")
    try:
        from ..runtime import Runtime
        rt = Runtime()
        print(f"models: {rt.model_registry.names()}")
        print(f"tools : {rt.tool_registry.names()}")
        print(f"plugins: {len(rt.plugin_manager.list())}")
        print("✓ doctor OK")
        return 0
    except Exception as e:
        print(f"✗ doctor failed: {e}")
        return 1


def _introspect(what: str, config) -> int:
    rt = _runtime(config)
    if what == "models":
        for n in rt.model_registry.names():
            print(n)
    elif what == "tools":
        for n in rt.tool_registry.names():
            print(n)
    elif what == "plugins":
        print(json.dumps(rt.plugin_manager.list(), indent=2, ensure_ascii=False))
    elif what == "skills":
        for n in rt.skill_registry.names():
            print(n)
    return 0


async def _run(args, config) -> int:
    rt = _runtime(config)
    from ..agent.base import AgentConfig
    cfg = AgentConfig(loop=args.loop, max_steps=args.max_steps)
    result = await rt.run_agent(cfg, args.task)
    print(json.dumps(result.to_dict(), indent=2, ensure_ascii=False))
    return 0 if result.ok else 1


async def _chat(args, config) -> int:
    rt = _runtime(config)
    from ..agent.base import AgentConfig
    print("harnesskit chat — type /exit to quit")
    cfg = AgentConfig(loop="react")
    while True:
        try:
            task = input("\nyou> ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if task in ("/exit", "/quit", ""):
            break
        result = await rt.run_agent(cfg, task)
        print(f"agent> {result.answer}")
    return 0


def _serve(args, config) -> int:
    import uvicorn
    rt = _runtime(config)
    from ..api.app import create_app
    app = create_app(rt, api_key=args.api_key)
    uvicorn.run(app, host=args.host, port=args.port)
    return 0


if __name__ == "__main__":
    sys.exit(main())
