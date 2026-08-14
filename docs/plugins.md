# 插件系统

## 理念

「一切皆插件」。模型、工具、技能、记忆、沙箱、循环、Provider 都是插件，
统一由 `PluginManager` 管理生命周期。

## PluginSpec 字段

| 字段 | 说明 |
|------|------|
| name | 插件唯一名称 |
| version | 版本号 |
| kind | 类型：model/tool/skill/loop/memory/sandbox/provider/hook |
| entrypoint | `"pkg.module:Object"` 入口 |
| dependencies | 依赖插件名列表 |
| config_schema | 配置 JSON Schema |

## 注册与加载

```python
from harnesskit.plugin import PluginManager, PluginSpec, PluginKind

pm = PluginManager()
pm.register(PluginSpec(
    name="my-tool", version="0.1.0", kind=PluginKind.TOOL.value,
    entrypoint="my_pkg.my_tool:MyTool"))
pm.load("my-tool")
```

## 热重载

```python
pm.reload("my-tool")
```

## 从目录发现

放置 `plugin.json` 清单文件，调用 `discover_directory(path)` 自动发现。

## 从 entry points 发现

第三方包在 `pyproject.toml` 声明 `[project.entry-points."harnesskit.plugins"]`，
`discover_entry_points()` 自动收集。
