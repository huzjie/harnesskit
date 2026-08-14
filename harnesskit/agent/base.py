"""Core agent primitives shared by all loop strategies."""
from __future__ import annotations

import time
from dataclasses import dataclass, field
from typing import Any, AsyncIterator

from ..model.base import Message, ModelProvider, ModelResponse
from ..tool.registry import ToolRegistry
from ..utils.errors import HarnessKitError, Timeout


@dataclass
class AgentConfig:
    name: str = "agent"
    system_prompt: str = "You are a helpful, reliable assistant."
    loop: str = "react"                       # react | plan-execute | autonomous
    max_steps: int = 12
    max_tokens: int = 4096
    temperature: float = 0.7
    timeout: float = 120.0
    tools: list[str] = field(default_factory=list)
    allow_stream: bool = True
    extra: dict[str, Any] = field(default_factory=dict)


@dataclass
class AgentStep:
    index: int
    kind: str                                  # thought|action|observation|answer|plan
    content: str
    tool_name: str | None = None
    tool_input: dict | None = None
    tool_output: str | None = None
    tokens: int = 0
    elapsed_ms: float = 0.0

    def to_dict(self) -> dict:
        return {
            "index": self.index, "kind": self.kind, "content": self.content,
            "tool_name": self.tool_name, "tool_input": self.tool_input,
            "tool_output": self.tool_output, "tokens": self.tokens,
            "elapsed_ms": self.elapsed_ms,
        }


@dataclass
class AgentResult:
    ok: bool
    answer: str
    steps: list[AgentStep] = field(default_factory=list)
    total_tokens: int = 0
    elapsed_ms: float = 0.0
    error: str | None = None

    def to_dict(self) -> dict:
        return {
            "ok": self.ok, "answer": self.answer,
            "steps": [s.to_dict() for s in self.steps],
            "total_tokens": self.total_tokens, "elapsed_ms": self.elapsed_ms,
            "error": self.error,
        }


class Agent:
    """A configured agent that binds a model, tools and memory to a loop."""

    def __init__(self, config: AgentConfig, model: ModelProvider,
                 tools: ToolRegistry | None = None,
                 memory: Any | None = None, sandbox: Any | None = None):
        self.config = config
        self.model = model
        self.tools = tools or ToolRegistry()
        self.memory = memory
        self.sandbox = sandbox
        self._messages: list[Message] = []

    @property
    def name(self) -> str:
        return self.config.name

    async def run(self, task: str, **kw) -> AgentResult:
        from .controller import AgentController
        ctl = AgentController(self.model, self.tools, self.memory, self.sandbox)
        return await ctl.run(self.config, task, **kw)

    async def stream(self, task: str, **kw) -> AsyncIterator[dict]:
        from .controller import AgentController
        ctl = AgentController(self.model, self.tools, self.memory, self.sandbox)
        async for chunk in ctl.stream(self.config, task, **kw):
            yield chunk
