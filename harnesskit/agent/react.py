"""ReAct loop: interleave reasoning (Thought) and tool use (Action/Observation)."""
from __future__ import annotations

from .base import AgentConfig, AgentResult, AgentStep
from .executor import ToolExecutor
from ..model.base import Message, ModelProvider, ToolCall
from ..tool.registry import ToolRegistry


class ReActLoop:
    """The classic reason-and-act loop with explicit tool-call termination."""

    def __init__(self, model: ModelProvider, tools: ToolRegistry,
                 memory=None, sandbox=None):
        self.model = model
        self.tools = tools
        self.memory = memory
        self.executor = ToolExecutor(tools, sandbox=sandbox)

    async def run(self, config: AgentConfig, task: str, **kw) -> AgentResult:
        messages = [Message.system(config.system_prompt), Message.user(task)]
        steps: list[AgentStep] = []
        total_tokens = 0
        for i in range(config.max_steps):
            resp: ModelResponse = await self.model.complete(
                messages, tools=self.tools.as_functions(), temperature=config.temperature,
                max_tokens=config.max_tokens,
            )
            total_tokens += resp.usage.get("total", 0)
            msg = resp.to_message()
            messages.append(msg)

            if not resp.tool_calls:
                steps.append(AgentStep(i, "answer", resp.content or ""))
                return AgentResult(True, resp.content or "", steps, total_tokens)

            for tc in resp.tool_calls:
                out = await self.executor.execute(tc)
                steps.append(AgentStep(i, "action", "", tc.name, tc.arguments, out))
                messages.append(Message.tool(out, tc.id))

        steps.append(AgentStep(config.max_steps, "answer", "step limit reached"))
        return AgentResult(False, "step limit reached", steps, total_tokens)
