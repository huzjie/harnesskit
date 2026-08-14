# 多 Agent 编排

## 拓扑

| 拓扑 | 说明 |
|------|------|
| `sequential` | 顺序执行，前一 Agent 输出作为下一 Agent 输入 |
| `parallel` | 并行执行同一任务，合并结果 |
| `hierarchical` | Leader 分解任务 → 派发给 Worker → 汇总 |

## 示例

```python
from harnesskit.orchestration.parallel import ParallelOrchestrator

results = await ParallelOrchestrator([agent1, agent2]).run("任务")
```
