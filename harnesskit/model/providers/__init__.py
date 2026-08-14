"""Convenience providers with sensible defaults (thin wrappers over openai-compat)."""
from .deepseek import DeepSeekProvider
from .qwen import QwenProvider
from .kimi import KimiProvider
from .glm import GLMProvider
from .together import TogetherProvider
from .groq import GroqProvider
from .vllm import VLLMProvider
from .openrouter import OpenRouterProvider

__all__ = ["DeepSeekProvider", "QwenProvider", "KimiProvider", "GLMProvider",
           "TogetherProvider", "GroqProvider", "VLLMProvider", "OpenRouterProvider"]
