"""Trace an agent run with the built-in tracer."""
import asyncio
from harnesskit.runtime import Runtime
from harnesskit.agent.base import AgentConfig
from harnesskit.observability import Tracer, Metrics

async def main():
    rt = Runtime()
    tracer = Tracer()
    metrics = Metrics()
    span = tracer.start("agent.run")
    r = await rt.run_agent(AgentConfig(name="obs"), "你好")
    tracer.end(span)
    metrics.incr("agent.runs")
    metrics.gauge("last.tokens", r.total_tokens)
    print(tracer.to_dict())
    print(metrics.snapshot())

asyncio.run(main())
