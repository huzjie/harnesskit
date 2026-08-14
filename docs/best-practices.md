# 最佳实践

1. 生产环境启用 `HK_API_KEY`。
2. 敏感命令用 Docker 沙箱。
3. 控制 `max_steps` 防止失控循环。
4. 工具输出默认截断，合理设置上限。
5. 用 `MemorySummarizer` 控制长对话上下文。
6. 用 `RateLimiter` 保护外部 API 调用。
