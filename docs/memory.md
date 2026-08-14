# 记忆系统

## 后端

| 后端 | 说明 |
|------|------|
| `session` | 进程内会话记忆（默认，非持久） |
| `sqlite` | SQLite 持久记忆 |
| `file` | JSON 文件持久记忆 |

## 配置

```yaml
memory:
  backend: "sqlite"
  path: "data/memory.db"
```

## 摘要压缩

`MemorySummarizer` 用模型把长对话压缩成滚动摘要，控制上下文长度。
