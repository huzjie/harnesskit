# Hooks

生命周期钩子：`on_start` / `on_step` / `on_end`。

```python
from harnesskit.hooks import LoggingHook, TimingHook, HookManager

manager = HookManager([LoggingHook(), TimingHook()])
await manager.on_start(ctx)
# ... run agent ...
await manager.on_end(ctx)
```

内置：`LoggingHook`、`TimingHook`、`MetricsHook`。自定义只需继承 `Hook`。
