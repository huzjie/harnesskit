"""Configure a real model (DeepSeek via OpenAI-compatible API) and run an agent."""
import asyncio

from harnesskit.runtime import Runtime
from harnesskit.agent.base import AgentConfig


async def main():
    rt = Runtime({
        "models": {
            "deepseek": {
                "provider": "openai-compat",
                "base_url": "https://api.deepseek.com/v1",
                "api_key": "YOUR_DEEPSEEK_API_KEY",
                "model": "deepseek-chat",
            }
        },
        "agent": {"model": "deepseek"},
    })
    cfg = AgentConfig(
        name="assistant", loop="react",
        system_prompt="You are a helpful assistant.",
        tools=["web_fetch", "web_search"],
    )
    result = await rt.run_agent(cfg, "Summarize today's top AI news.")
    print(result.answer)


if __name__ == "__main__":
    asyncio.run(main())
