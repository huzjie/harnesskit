"""Autonomous loop: run until the model emits a final answer token or budget ends."""
from __future__ import annotations

from .base import AgentConfig, AgentResult, AgentStep
from .executor import ToolExecutor
from ..model.base import Message, ModelProvider
from ..tool.registry import ToolRegistry

_FINAL_MARKERS = ("<final>", "FINAL_ANSWER:", "DONE")


class AutonomousLoop:
    def __init__(self, model: ModelProvider, tools: ToolRegistry,
                 memory=None, sandbox=None):
        self.model = model
        self.tools = tools
        self.executor = ToolExecutor(tools, sandbox=sandbox)

    async def run(self, config: AgentConfig, task: str, **kw) -> AgentResult:
        messages = [Message.system(config.system_prompt), Message.user(task)]
        steps: list[AgentStep] = []
        total_tokens = 0
        for i in range(config.max_steps):
            resp = await self.model.complete(
                messages, tools=self.tools.as_functions(),
                temperature=config.temperature, max_tokens=config.max_tokens)
            total_tokens += resp.usage.get("total", 0)
            content = resp.content or ""
            messages.append(resp.to_message())
            if any(m in content for m in _FINAL_MARKERS) and not resp.tool_calls:
                answer = content
                for m in _FINAL_MARKERS:
                    answer = answer.replace(m, "").strip()
                steps.append(AgentStep(i, "answer", answer))
                return AgentResult(True, answer, steps, total_tokens)
            if not resp.tool_calls:
                steps.append(AgentStep(i, "answer", content))
                return AgentResult(True, content, steps, total_tokens)
            for tc in resp.tool_calls:
                out = await self.executor.execute(tc)
                steps.append(AgentStep(i, "action", "", tc.name, tc.arguments, out))
                messages.append(Message.tool(out, tc.id))
        return AgentResult(False, "budget exhausted", steps, total_tokens)
