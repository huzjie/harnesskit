"""HTTP client for the harnesskit control plane (stdlib-only)."""
from __future__ import annotations

import json
import urllib.request
from typing import Any

from .types import AgentRunResult


class Client:
    def __init__(self, base_url: str = "http://localhost:8000",
                 api_key: str | None = None, timeout: float = 300.0):
        self.base_url = base_url.rstrip("/")
        self.api_key = api_key
        self.timeout = timeout

    def _headers(self) -> dict:
        h = {"Content-Type": "application/json"}
        if self.api_key:
            h["x-api-key"] = self.api_key
        return h

    def _post(self, path: str, payload: dict) -> dict:
        data = json.dumps(payload).encode("utf-8")
        req = urllib.request.Request(f"{self.base_url}{path}", data=data,
                                     method="POST", headers=self._headers())
        with urllib.request.urlopen(req, timeout=self.timeout) as r:
            return json.loads(r.read().decode("utf-8"))

    def _get(self, path: str) -> dict:
        req = urllib.request.Request(f"{self.base_url}{path}", headers=self._headers())
        with urllib.request.urlopen(req, timeout=self.timeout) as r:
            return json.loads(r.read().decode("utf-8"))

    def health(self) -> dict:
        return self._get("/healthz")

    def chat(self, task: str, **kw) -> AgentRunResult:
        payload = {"task": task, **kw}
        return AgentRunResult.from_dict(self._post("/chat", payload))

    def run_agent(self, task: str, **kw) -> AgentRunResult:
        return self.chat(task, **kw)

    def list_tools(self) -> list[dict]:
        return self._get("/tools")

    def list_models(self) -> list[dict]:
        return self._get("/agents/models")

    def list_plugins(self) -> list[dict]:
        return self._get("/plugins")

    def run_tool(self, name: str, arguments: dict) -> dict:
        return self._post(f"/tools/{name}/run", arguments)
