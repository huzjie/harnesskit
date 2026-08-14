# 可观测性

- `Tracer`：span 追踪（agent/tool/model 调用耗时）。
- `Metrics`：计数器 / 仪表盘。
- `EventBus`：轻量发布订阅。

```python
from harnesskit.observability import Tracer
tracer = Tracer()
span = tracer.start("agent.run")
# ...
tracer.end(span)
print(tracer.to_dict())
```
