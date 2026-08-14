# 架构设计

## 分层架构

harnesskit 采用严格的分层设计，从下到上依次为：

1. **内核层（core）**：插件系统、工具基类、Provider 基类、错误体系。零第三方依赖。
2. **能力层（capabilities）**：模型 Provider、工具集、技能、记忆、沙箱、上下文、文件系统。
3. **编排层（orchestration）**：Agent 循环（react/plan-execute/autonomous）+ 多 Agent 拓扑。
4. **接入层（interfaces）**：FastAPI 控制面、CLI、Python/TS SDK、Web 控制台。

## 核心抽象

### PluginSpec
每个插件声明：名称、版本、类型（kind）、入口点（entrypoint）、依赖、配置 schema。

### PluginManager
负责注册/加载/卸载/热重载，加载前先做依赖拓扑排序（Kahn 算法），
保证依赖插件先于被依赖插件加载。

### ModelProvider
统一 `complete(messages, tools, ...) -> ModelResponse` 接口，屏蔽各家 API 差异。

### Tool
统一 `run(arguments, sandbox) -> Any` 接口 + `to_schema()` 生成 JSON Schema。

### AgentLoop
`run(config, task) -> AgentResult`，三种内置循环 + 可插拔自定义循环。

## 数据流

```
用户任务 → AgentController → 选定 Loop → Model.complete()
   → (有 tool_calls?) → ToolExecutor → Tool.run() → 观测回填
   → (无 tool_calls?) → 输出最终答案 → AgentResult
```

## 设计原则

1. **零依赖内核**：核心路径只用标准库，mock 模式离线可跑。
2. **约定优于配置**：默认 `react` 循环 + mock 模型，开箱即用。
3. **失败可观测**：工具异常被捕获并回填为观测，Agent 可自纠正。
4. **安全默认**：路径逃逸防护、命令黑名单、沙箱隔离。
