# API 参考

## 健康检查

`GET /healthz` → `{"status":"ok","version":"0.1.0","models":[...],"tools":[...],"plugins":7}`

## 运行 Agent

`POST /chat`

```json
{"task": "任务", "loop": "react", "tools": ["web_search"], "max_steps": 12}
```

响应：

```json
{"ok": true, "answer": "...", "steps": [...], "total_tokens": 123, "elapsed_ms": 456}
```

## OpenAI 兼容

`POST /v1/chat/completions` 接受标准 OpenAI 消息格式。

## 鉴权

设置 `HK_API_KEY` 后，请求需携带 `x-api-key` 头。
