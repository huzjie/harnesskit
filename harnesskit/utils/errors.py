"""Unified exception hierarchy for harnesskit."""


class HarnessKitError(Exception):
    """Base error for all harnesskit failures."""

    def __init__(self, message: str, *, code: str = "ERR", detail: dict | None = None):
        super().__init__(message)
        self.message = message
        self.code = code
        self.detail = detail or {}

    def to_dict(self) -> dict:
        return {"code": self.code, "message": self.message, "detail": self.detail}


class PluginError(HarnessKitError):
    def __init__(self, message, **kw):
        super().__init__(message, code="PLUGIN", **kw)


class ToolError(HarnessKitError):
    def __init__(self, message, **kw):
        super().__init__(message, code="TOOL", **kw)


class ModelError(HarnessKitError):
    def __init__(self, message, **kw):
        super().__init__(message, code="MODEL", **kw)


class ConfigError(HarnessKitError):
    def __init__(self, message, **kw):
        super().__init__(message, code="CONFIG", **kw)


class SandboxError(HarnessKitError):
    def __init__(self, message, **kw):
        super().__init__(message, code="SANDBOX", **kw)


class MemoryError(HarnessKitError):
    def __init__(self, message, **kw):
        super().__init__(message, code="MEMORY", **kw)


class ValidationError(HarnessKitError):
    def __init__(self, message, **kw):
        super().__init__(message, code="VALIDATION", **kw)


class TimeoutError(HarnessKitError):
    def __init__(self, message, **kw):
        super().__init__(message, code="TIMEOUT", **kw)


# backward-compatible alias
Timeout = TimeoutError
