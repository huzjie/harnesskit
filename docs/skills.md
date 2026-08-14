# 技能系统

技能是一个「指令 + 可选工具」的命名 bundle，用 markdown 文件承载。

## 技能文件格式

```markdown
---
{"name": "time-tools", "description": "回答时间日期问题", "tools": ["current_time"]}
---
# time-tools

回答日期时间问题时，使用 current_time 工具。
```

## 加载

```yaml
skills:
  dir: "./skills"
```

```python
from harnesskit.skill import SkillManager
manager = SkillManager()
manager.load_dir("./skills")
```

## 注入

技能指令可在系统提示词中拼接，引导 Agent 按技能规范执行。
