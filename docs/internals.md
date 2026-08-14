# 内部实现要点

- **依赖拓扑排序**：Kahn 算法，保证插件加载顺序。
- **Schema 生成**：Tool 参数 → JSON Schema → OpenAI function。
- **错误回填**：工具异常转成观测消息，让 Agent 自纠正。
- **路径安全**：`resolve()` + 前缀校验防逃逸。
- **零依赖 HTTP**：stdlib `urllib` + `asyncio.to_thread`。
