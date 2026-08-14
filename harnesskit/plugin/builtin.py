"""Built-in plugin registry for the stdlib core."""
from __future__ import annotations

from .spec import PluginSpec, PluginKind


def builtin_plugins() -> list[PluginSpec]:
    return [
        PluginSpec(
            name="mock", version="0.1.0", kind=PluginKind.MODEL.value,
            entrypoint="harnesskit.model.mock:MockProvider",
            description="Offline deterministic model provider (zero dependencies).",
        ),
        PluginSpec(
            name="openai-compat", version="0.1.0", kind=PluginKind.MODEL.value,
            entrypoint="harnesskit.model.openai_compat:OpenAICompatProvider",
            description="OpenAI-compatible provider (DeepSeek/Qwen/Kimi/GLM/vLLM/GPT).",
            config_schema={"base_url": "string", "api_key": "string", "model": "string"},
        ),
        PluginSpec(
            name="ollama", version="0.1.0", kind=PluginKind.MODEL.value,
            entrypoint="harnesskit.model.ollama:OllamaProvider",
            description="Local Ollama provider.",
        ),
        PluginSpec(
            name="react", version="0.1.0", kind=PluginKind.LOOP.value,
            entrypoint="harnesskit.agent.react:ReActLoop",
            description="Reason-Act-Observe agent loop.",
        ),
        PluginSpec(
            name="plan-execute", version="0.1.0", kind=PluginKind.LOOP.value,
            entrypoint="harnesskit.agent.plan_execute:PlanExecuteLoop",
            description="Plan-then-execute agent loop.",
        ),
        PluginSpec(
            name="sqlite-memory", version="0.1.0", kind=PluginKind.MEMORY.value,
            entrypoint="harnesskit.memory.sqlite_store:SqliteMemoryStore",
            description="SQLite-backed session and long-term memory.",
        ),
        PluginSpec(
            name="subprocess-sandbox", version="0.1.0", kind=PluginKind.SANDBOX.value,
            entrypoint="harnesskit.sandbox.subprocess_sandbox:SubprocessSandbox",
            description="Sandboxed subprocess execution with resource limits.",
        ),
    ]
