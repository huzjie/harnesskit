# 快速开始

## 安装

```bash
git clone https://github.com/huzjie/harnesskit.git
cd harnesskit
pip install -e ".[full]"
```

## 首次运行

```bash
harnesskit doctor
```

应输出类似：

```
harnesskit 0.1.0
python: 3.12.x on Windows
models: ['mock']
tools : ['web_fetch', 'http_request', 'file', 'shell', 'web_search', 'python']
plugins: 7
✓ doctor OK
```

## 配置真实模型

复制 `config.example.yaml` 为 `config.yaml`，填入 API Key，详见
[models.md](models.md) 与 [configuration.md](configuration.md)。

## 运行 Agent

```bash
harnesskit run "你的任务" --loop react --max-steps 12
```

## 启动 API

```bash
harnesskit serve --port 8000
```

## 用 SDK 调用

```python
from harnesskit_sdk import Client

client = Client("http://localhost:8000")
result = client.chat("你好")
print(result.answer)
```
