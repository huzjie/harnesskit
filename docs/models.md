# 模型接入

## Provider 类型

| Provider | 说明 |
|----------|------|
| `openai-compat` | 通用 OpenAI 兼容协议（DeepSeek/Qwen/Kimi/GLM/vLLM/GPT） |
| `anthropic` | Anthropic Messages API |
| `gemini` | Google Gemini |
| `ollama` | 本地 Ollama |
| `mock` | 离线确定性（无需网络） |

## 配置示例

```yaml
models:
  deepseek:
    provider: "openai-compat"
    base_url: "https://api.deepseek.com/v1"
    api_key: "sk-..."
    model: "deepseek-chat"
  qwen:
    provider: "openai-compat"
    base_url: "https://dashscope.aliyuncs.com/compatible-mode/v1"
    api_key: "sk-..."
    model: "qwen-plus"
```

## 自定义 Provider

继承 `ModelProvider` 并实现 `complete()`：

```python
from harnesskit.model.base import ModelProvider, ModelResponse, Message

class MyProvider(ModelProvider):
    name = "my-provider"
    async def complete(self, messages, *, tools=None, temperature=0.7,
                       max_tokens=4096, **kw):
        # 调用你的模型
        return ModelResponse(content="...")
```
