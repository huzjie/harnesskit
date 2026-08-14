"""Runtime — the single entry point that wires plugins into a working agent."""
from __future__ import annotations

from .agent.base import Agent, AgentConfig, AgentResult
from .agent.controller import AgentController
from .model.mock import MockProvider
from .model.registry import ModelRegistry
from .plugin.builtin import builtin_plugins
from .plugin.manager import PluginManager
from .sandbox.policy import SandboxPolicy
from .sandbox.subprocess_sandbox import SubprocessSandbox
from .skill.base import SkillRegistry
from .skill.manager import SkillManager
from .tool.registry import ToolRegistry
from .tool.builtin import BUILTIN_TOOLS
from .utils.config import Config, merge_config


class Runtime:
    """Assemble models, tools, skills, memory and sandbox from config."""

    def __init__(self, config: dict | None = None):
        self.config = Config(config or {})
        self.plugin_manager = PluginManager()
        for spec in builtin_plugins():
            self.plugin_manager.register(spec)
        # discover external plugins
        from .plugin.discover import discover_entry_points, discover_directory
        self.plugin_manager.register_many(discover_entry_points())
        plugins_dir = self.config.get_path("plugins.dir", "")
        if plugins_dir:
            self.plugin_manager.register_many(discover_directory(plugins_dir))

        self.model_registry = ModelRegistry()
        self.tool_registry = ToolRegistry()
        self.skill_registry = SkillRegistry()
        self._memory = None
        self.sandbox = None
        self._configure()

    def _configure(self):
        # tools
        self.tool_registry.register_many([t() for t in BUILTIN_TOOLS])

        # models
        models_cfg = self.config.get_path("models", {}) or {}
        for name, mc in models_cfg.items():
            provider = mc.get("provider", "openai-compat")
            if provider == "openai-compat":
                from .model.openai_compat import OpenAICompatProvider
                self.model_registry.register(name, OpenAICompatProvider(
                    base_url=mc.get("base_url", ""), api_key=mc.get("api_key", ""),
                    model=mc.get("model", name)))
            elif provider == "ollama":
                from .model.ollama import OllamaProvider
                self.model_registry.register(name, OllamaProvider(
                    model=mc.get("model", name), base_url=mc.get("base_url", "")))
            elif provider == "anthropic":
                from .model.anthropic import AnthropicProvider
                self.model_registry.register(name, AnthropicProvider(
                    api_key=mc.get("api_key", ""), model=mc.get("model", name)))
            elif provider == "gemini":
                from .model.gemini import GeminiProvider
                self.model_registry.register(name, GeminiProvider(
                    api_key=mc.get("api_key", ""), model=mc.get("model", name)))
        # always provide a mock model for offline/demo
        if "mock" not in self.model_registry:
            self.model_registry.register("mock", MockProvider())

        # memory
        mem_cfg = self.config.get_path("memory", {}) or {}
        backend = mem_cfg.get("backend", "session")
        if backend == "sqlite":
            from .memory.sqlite_store import SqliteMemoryStore
            self._memory = SqliteMemoryStore(mem_cfg.get("path", "data/memory.db"))
        elif backend == "file":
            from .memory.file_store import FileMemoryStore
            self._memory = FileMemoryStore(mem_cfg.get("path", "data/memory"))
        else:
            from .memory.session import SessionMemory
            self._memory = SessionMemory()

        # sandbox
        sb_cfg = self.config.get_path("sandbox", {}) or {}
        policy = SandboxPolicy(workspace=sb_cfg.get("workspace"),
                               allow_network=sb_cfg.get("allow_network", True))
        if sb_cfg.get("backend") == "docker":
            from .sandbox.docker_sandbox import DockerSandbox
            self.sandbox = DockerSandbox(image=sb_cfg.get("image", "python:3.12-slim"),
                                         workspace=sb_cfg.get("workspace"), policy=policy)
        else:
            self.sandbox = SubprocessSandbox(workspace=sb_cfg.get("workspace"),
                                             policy=policy)

        # skills
        skills_dir = self.config.get_path("skills.dir", "")
        if skills_dir:
            SkillManager(self.skill_registry).load_dir(skills_dir)

    @property
    def memory(self):
        return self._memory

    def default_model(self):
        default = self.config.get_path("agent.model", "mock")
        return self.model_registry.get(default)

    def create_agent(self, config: AgentConfig) -> Agent:
        return Agent(config, self.default_model(), self.tool_registry,
                     self._memory, self.sandbox)

    async def run_agent(self, config: AgentConfig, task: str) -> AgentResult:
        ctl = AgentController(self.default_model(), self.tool_registry,
                              self._memory, self.sandbox)
        return await ctl.run(config, task)
