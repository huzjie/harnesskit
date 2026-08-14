# 🧩 harnesskit

<div align="center">

**A plugin-first AI agent runtime — "everything is a plugin."**

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org)
[![License](https://img.shields.io/badge/License-Apache--2.0-green)](LICENSE)
[![Zero-Dependency Core](https://img.shields.io/badge/Core-zero--dependency-important)](#-zero-dependency-core)
[![CI](https://img.shields.io/badge/CI-GitHub%20Actions-2088FF)](.github/workflows/ci.yml)
[![Docker](https://img.shields.io/badge/Docker-ready-2496ED)](Dockerfile)
[![K8s](https://img.shields.io/badge/Kubernetes-ready-326CE5)](k8s)

*把大模型装上「手」和「脚」—— 模型是大脑，harnesskit 是身体。*

</div>

---

## 为什么会有这个项目

2026-08-14，DeepSeek 正式开源了它的 Agent 运行框架 **DeepSeek Harness（DSH）**，核心理念是
「**一切皆插件**」：模型、工具、技能、会话记忆、沙箱、文件系统、Agent 循环、甚至 UI，
全部模块化、可热插拔。这标志着大模型竞争从「基础模型层」正式进入「**执行层 / Agent 运行时层**」。

**harnesskit** 是这一思想的独立实现：一个**跨 Provider、跨框架、可插拔、企业级**的通用
Agent 运行时。它不绑定任何一家模型厂商——DeepSeek、Qwen、Kimi、GLM、OpenAI、Anthropic、
Gemini、Ollama、vLLM 都能接；它的内核**零第三方依赖**（纯 Python 标准库），mock 模式下
完全离线可跑，填上 API Key 就能直连真实模型。

> **一句话**：如果你想要一个「模型(大脑) + Harness(身体) = 智能体」的可控、可扩展、
> 可私有化部署的执行层底座，这就是给你的完整方案。

---

## ✨ 核心特性

- 🧩 **一切皆插件**：模型、工具、技能、记忆后端、沙箱、Agent 循环、Provider 全部可插拔，
  支持运行时**热加载 / 热卸载 / 热重载**，依赖自动拓扑排序。
- 🧠 **三种 Agent 循环**：`react`（思考-行动-观察）、`plan-execute`（先规划后执行）、
  `autonomous`（自主循环直到完成）。
- 🌐 **多 Provider**：OpenAI 兼容协议一键接入 DeepSeek / Qwen / Kimi / GLM / vLLM / GPT，
  另有 Anthropic、Gemini、Ollama 专用适配器，以及**离线 Mock**（零网络、零依赖）。
- 🔧 **内置工具集**：网页抓取、HTTP 请求、文件读写、Shell 执行、Web 搜索、Python 执行，
  每个工具都带 JSON Schema、沙箱约束与错误隔离。
- 🧠 **分层记忆**：会话记忆 / SQLite 持久记忆 / 文件持久记忆 + 对话摘要压缩。
- 🛡️ **执行沙箱**：子进程沙箱 + Docker 沙箱，资源限制 + 命令黑名单策略。
- 📦 **多 Agent 编排**：顺序（sequential）、并行（parallel）、层级（hierarchical）三种拓扑。
- 🔌 **控制面**：FastAPI REST API + OpenAI 兼容 `/v1/chat/completions` 端点 + 可选 API Key 鉴权。
- 🖥️ **Web 控制台**：React 深色主题，Agent 对话 + 工具/插件/模型实时查看。
- 🛠️ **CLI**：`run` / `serve` / `chat` / `doctor` / `models` / `tools` / `plugins` / `skills`。
- 📚 **双语言 SDK**：Python SDK + TypeScript SDK。
- ☸️ **完整部署**：Docker 多阶段构建、docker-compose、Kubernetes、Helm、GitHub Actions CI + CodeQL。

---

## 🚀 快速开始

### 前置要求

- Python **3.10+**（核心零依赖；API 控制面需 `fastapi` + `uvicorn`）

### 安装

```bash
git clone https://github.com/huzjie/harnesskit.git
cd harnesskit

# 核心（零依赖，mock 模式直接跑）
pip install -e .

# 完整（含 API 控制面 + YAML 配置）
pip install -e ".[full]"
```

### 30 秒跑起来（离线 Mock，无需任何 Key）

```bash
harnesskit doctor                     # 环境自检
harnesskit models                     # 列出模型（含 mock）
harnesskit tools                      # 列出内置工具
harnesskit run "什么是 AI Agent 运行时？"   # 用 mock 模型跑一个 Agent
```

### 接入真实模型（DeepSeek 示例）

编辑 `config.yaml`（可从 `config.example.yaml` 复制）：

```yaml
agent:
  model: "deepseek"
  loop: "react"
models:
  deepseek:
    provider: "openai-compat"
    base_url: "https://api.deepseek.com/v1"
    api_key: "你的 DeepSeek API Key"
    model: "deepseek-chat"
```

然后：

```bash
harnesskit run "帮我总结今天 AI 圈的三个热点" --loop react
```

### 启动控制面 + Web 控制台

```bash
harnesskit serve --host 0.0.0.0 --port 8000
```

打开 `http://localhost:8000/docs` 看 API 文档；前端控制台：

```bash
cd web && npm install --legacy-peer-deps && npm run dev
```

---

## 🧠 核心概念

```
┌─────────────────────────────────────────────────────────────┐
│                        Agent 循环                            │
│   react · plan-execute · autonomous   (可插拔 loop 插件)      │
├─────────────────────────────────────────────────────────────┤
│  PluginManager ── 注册 / 加载 / 卸载 / 热重载 / 依赖解析       │
├──────────┬──────────┬──────────┬──────────┬────────────────┤
│  Model   │  Tool    │  Skill   │  Memory  │  Sandbox       │
│ Provider │ 系统     │ 技能包   │ 会话/持久 │  子进程/Docker  │
├──────────┴──────────┴──────────┴──────────┴────────────────┤
│            控制面 (FastAPI) + CLI + SDK + Web 控制台          │
└─────────────────────────────────────────────────────────────┘
```

### 「一切皆插件」长什么样

任何一个能力都是一个 `PluginSpec`：

```python
from harnesskit.plugin import PluginSpec, PluginKind

spec = PluginSpec(
    name="my-model",
    version="0.1.0",
    kind=PluginKind.MODEL.value,
    entrypoint="my_package.my_model:MyModelProvider",
    dependencies=[],                 # 依赖其他插件，自动拓扑排序
)
```

运行时注册、加载、热重载：

```python
from harnesskit.plugin import PluginManager

pm = PluginManager()
pm.register(spec)
pm.load("my-model")          # 加载
pm.reload("my-model")        # 热重载
pm.unload("my-model")        # 卸载
```

---

## 📁 目录结构

```
harnesskit/
├── harnesskit/
│   ├── agent/            # Agent 基类 + 3 种循环 + 执行器 + 控制器
│   ├── model/            # Provider 抽象 + OpenAI兼容/Anthropic/Gemini/Ollama/Mock
│   ├── tool/             # 工具基类 + 注册表 + Schema + 分发器 + 6 个内置工具
│   ├── plugin/           # 插件系统（规范/管理器/注册表/加载器/依赖/发现/热重载）
│   ├── skill/            # 技能系统（markdown 技能包加载）
│   ├── memory/           # 记忆（会话/SQLite/文件 + 摘要压缩）
│   ├── sandbox/          # 沙箱（子进程/Docker + 安全策略）
│   ├── context/          # 上下文窗口 + 压缩
│   ├── fs/               # 工作区 + 虚拟文件系统
│   ├── orchestration/    # 多 Agent 编排（顺序/并行/层级）
│   ├── api/              # FastAPI 控制面（路由 + 中间件 + 鉴权）
│   ├── cli/              # 命令行
│   ├── utils/            # 日志/错误/配置/JSON
│   └── runtime.py        # Runtime 装配入口
├── sdk/
│   ├── python/           # Python SDK
│   └── typescript/       # TypeScript SDK
├── web/                  # React 控制台
├── examples/             # 7 个可运行示例
├── k8s/                  # Kubernetes 清单
├── helm/harnesskit/      # Helm chart
├── .github/workflows/    # CI / Docker 发布 / CodeQL
├── docs/                 # 完整文档
├── Dockerfile / docker-compose.yml
├── config.example.yaml / pyproject.toml / Makefile
└── LICENSE
```

---

## 🔧 内置工具

| 工具 | 名称 | 说明 |
|------|------|------|
| 网页抓取 | `web_fetch` | 抓取网页并提取正文 |
| HTTP 请求 | `http_request` | GET/POST/PUT/DELETE JSON 请求 |
| 文件操作 | `file` | 工作区内读写/列目录（防路径逃逸） |
| Shell | `shell` | 沙箱内执行命令 |
| 搜索 | `web_search` | DuckDuckGo 即时答案搜索（免 Key） |
| Python | `python` | 执行 Python 片段并捕获输出 |

---

## 🧰 CLI

| 命令 | 说明 |
|------|------|
| `harnesskit run <task>` | 跑一个 Agent 任务 |
| `harnesskit serve` | 启动 FastAPI 控制面 |
| `harnesskit chat` | 交互式对话 |
| `harnesskit doctor` | 环境自检 |
| `harnesskit models/tools/plugins/skills` | 内省各类插件 |

---

## 🔌 API 端点

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/healthz` | 健康检查 |
| GET | `/readyz` | 就绪检查 |
| POST | `/chat` | 运行 Agent |
| POST | `/agents/run` | 运行 Agent（别名） |
| POST | `/v1/chat/completions` | OpenAI 兼容端点 |
| GET | `/plugins` | 列出插件 |
| POST | `/plugins/{name}/load` | 加载插件 |
| POST | `/plugins/{name}/reload` | 热重载插件 |
| GET | `/tools` | 列出工具 |
| POST | `/tools/{name}/run` | 直接调用工具 |
| GET | `/skills` | 列出技能 |
| GET | `/agents/loops` | 列出循环策略 |
| GET | `/agents/models` | 列出模型 |

---

## 📦 部署

- **Docker**：`docker build -t harnesskit . && docker run -p 8000:8000 harnesskit`
- **docker-compose**：`docker compose up -d`
- **Kubernetes**：`kubectl apply -f k8s/`
- **Helm**：`helm install harnesskit ./helm/harnesskit`

---

## 📚 文档

详见 [`docs/`](docs/) 目录，覆盖架构、插件开发、模型接入、工具、记忆、沙箱、编排、安全、部署等全部主题。

---

## 🤝 贡献

欢迎 PR！请先阅读 [CONTRIBUTING](docs/contributing.md)。

## 📄 许可

[Apache-2.0](LICENSE) © huzjie
