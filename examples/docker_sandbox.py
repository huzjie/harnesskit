"""Run shell commands inside a Docker sandbox (requires docker)."""
import asyncio
from harnesskit.sandbox.docker_sandbox import DockerSandbox

async def main():
    sb = DockerSandbox(image="python:3.12-slim", workspace="./data/workspace")
    out = await sb.run_command("python -c 'print(1+1)'")
    print(out)

asyncio.run(main())
