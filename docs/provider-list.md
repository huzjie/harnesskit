# Provider 一览

| 厂商 | 类 | 说明 |
|------|----|----|
| DeepSeek | `DeepSeekProvider` | OpenAI 兼容 |
| 阿里 Qwen | `QwenProvider` | DashScope 兼容模式 |
| Kimi | `KimiProvider` | Moonshot |
| 智谱 GLM | `GLMProvider` | bigmodel.cn |
| OpenAI | `OpenAICompatProvider` | 通用 |
| Anthropic | `AnthropicProvider` | Messages API |
| Google | `GeminiProvider` | generateContent |
| Together | `TogetherProvider` | OpenAI 兼容 |
| Groq | `GroqProvider` | OpenAI 兼容 |
| vLLM | `VLLMProvider` | 自托管 |
| OpenRouter | `OpenRouterProvider` | 聚合 |
| Ollama | `OllamaProvider` | 本地 |
| Mock | `MockProvider` | 离线确定性 |

模型 profile 见 `harnesskit/model/profiles/*.json`。
