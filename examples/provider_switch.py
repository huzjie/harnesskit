"""Switch between providers without touching agent code."""
import asyncio
from harnesskit.runtime import Runtime
from harnesskit.agent.base import AgentConfig
from harnesskit.model.providers import DeepSeekProvider, QwenProvider

async def main():
    rt = Runtime()
    rt.model_registry.register("deepseek", DeepSeekProvider(api_key="sk-..."))
    rt.model_registry.register("qwen", QwenProvider(api_key="sk-..."))
    # provider is a property of the registry; agent code stays the same
    print("providers:", rt.model_registry.names())

asyncio.run(main())
