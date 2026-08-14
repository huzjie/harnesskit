# 故障排查

| 症状 | 排查 |
|------|------|
| `doctor` 失败 | 检查 Python 版本 ≥ 3.10 |
| 模型报错 | 检查 base_url / api_key / model 名 |
| 工具超时 | 调大 `max_timeout` 或检查网络 |
| 路径逃逸报错 | 确认路径在工作区内 |
| API 401 | 确认 `x-api-key` 与 `HK_API_KEY` 一致 |
