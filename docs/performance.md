# 性能建议

1. 长任务用 `plan-execute` 减少无效步骤。
2. 用 `ContextCompressor` 控制上下文长度。
3. 多任务用 `ParallelOrchestrator` 并发。
4. 外部 API 用 `RateLimiter` + 重试。
5. 生产用 httpx（`HK_HTTP_BACKEND=httpx`）提升并发。
