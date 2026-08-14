# 配置参考

完整配置见 `config.example.yaml`。关键节：

```yaml
agent:
  model: "deepseek"
  loop: "react"
  max_steps: 12

models:
  deepseek:
    provider: "openai-compat"
    base_url: "https://api.deepseek.com/v1"
    api_key: "sk-..."
    model: "deepseek-chat"

memory:
  backend: "sqlite"
  path: "data/memory.db"

sandbox:
  backend: "subprocess"
  workspace: "data/workspace"
  allow_network: true
```

环境变量：`HK_CONFIG`（配置路径）、`HK_API_KEY`（鉴权）、`HK_LOG_LEVEL`（日志级别）。
