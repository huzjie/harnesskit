# 工具系统

## 内置工具

| 工具 | 说明 |
|------|------|
| `web_fetch` | 网页抓取 + 正文提取 |
| `http_request` | 通用 HTTP 请求 |
| `file` | 工作区文件读写 |
| `shell` | 沙箱命令执行 |
| `web_search` | DuckDuckGo 搜索 |
| `python` | Python 片段执行 |

## 自定义工具

```python
from harnesskit.tool.base import Tool, ToolParam

class AddTool(Tool):
    name = "add"
    description = "Add two numbers."
    params = [
        ToolParam("a", "number", "first", required=True),
        ToolParam("b", "number", "second", required=True),
    ]
    async def run(self, arguments, sandbox=None, **kw):
        return arguments["a"] + arguments["b"]
```

注册后即可被 Agent 通过 tool-call 调用：

```python
rt = Runtime()
rt.tool_registry.register(AddTool())
```

## Schema 生成

`Tool.to_schema()` 自动生成 JSON Schema；`to_openai_function()` 生成
OpenAI function-call 格式，供模型 tool-call 使用。
