# 执行沙箱

## 后端

| 后端 | 说明 |
|------|------|
| `subprocess` | 本地子进程 + 资源限制（默认） |
| `docker` | 容器隔离执行 |

## 安全策略

`SandboxPolicy` 支持：

- 网络开关 `allow_network`
- 写权限 `allow_write`
- 命令黑名单 `deny_commands`
- 超时上限 `max_timeout`
- 输出上限 `max_output`

## 路径防护

`Workspace` / `FileTool` 强制解析路径并校验不逃逸工作区根目录。
