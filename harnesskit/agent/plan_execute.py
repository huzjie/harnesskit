"""Plan-Execute loop: draft a step plan first, then execute tool steps."""
from __future__ import annotations

import json

from .base import AgentConfig, AgentResult, AgentStep
from .executor import ToolExecutor
from ..model.base import Message, ModelProvider, ToolCall
from ..tool.registry import ToolRegistry
from ..utils.json_utils import extract_json


class PlanExecuteLoop:
    def __init__(self, model: ModelProvider, tools: ToolRegistry,
                 memory=None, sandbox=None):
        self.model = model
        self.tools = tools
        self.executor = ToolExecutor(tools, sandbox=sandbox)

    async def _plan(self, messages, config) -> list[str]:
        prompt = (Message.system(config.system_prompt +
                 "\n\nFirst produce a step-by-step plan as a JSON list of strings "
                 "{\"plan\": [\"step1\", \"step2\", ...]}. Then execute."))
        resp = await self.model.complete(
            messages + [prompt], tools=[], temperature=config.temperature)
        plan = extract_json(resp.content or "")
        if isinstance(plan, dict) and isinstance(plan.get("plan"), list):
            return [str(x) for x in plan["plan"]]
        return []

    async def run(self, config: AgentConfig, task: str, **kw) -> AgentResult:
        messages = [Message.system(config.system_prompt), Message.user(task)]
        steps: list[AgentStep] = []
        total_tokens = 0
        plan = await self._plan(messages, config)
        steps.append(AgentStep(0, "plan", json.dumps(plan, ensure_ascii=False)))

        for i in range(config.max_steps):
            resp = await self.model.complete(
                messages, tools=self.tools.as_functions(),
                temperature=config.temperature, max_tokens=config.max_tokens)
            total_tokens += resp.usage.get("total", 0)
            messages.append(resp.to_message())
            if not resp.tool_calls:
                steps.append(AgentStep(i, "answer", resp.content or ""))
                return AgentResult(True, resp.content or "", steps, total_tokens)
            for tc in resp.tool_calls:
                out = await self.executor.execute(tc)
                steps.append(AgentStep(i, "action", "", tc.name, tc.arguments, out))
                messages.append(Message.tool(out, tc.id))
        return AgentResult(False, "step limit reached", steps, total_tokens)
