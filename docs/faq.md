# FAQ

**Q: 核心真的零依赖吗？**
A: 是。`harnesskit.core` 只用 Python 标准库；mock 模型完全离线。API 控制面需要 fastapi/uvicorn（可选 `[full]`）。

**Q: 如何接入我的私有模型？**
A: 若它提供 OpenAI 兼容端点，用 `openai-compat`；否则继承 `ModelProvider` 自定义。

**Q: 工具执行安全吗？**
A: 有路径防护 + 命令黑名单 + 沙箱 + 输出截断；生产建议 Docker 沙箱。

**Q: 支持流式吗？**
A: 当前为一次性响应；流式在路线图中。
