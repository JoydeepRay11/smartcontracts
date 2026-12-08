"""Exception hierarchy. Errors carry enough context to be recorded in result JSON."""


class AegisError(Exception):
    """Base class for all AegisNS errors."""


class ConfigError(AegisError):
    pass


class ToolUnavailableError(AegisError):
    """An external tool (forge, halmos, solc, node, ...) is missing or unusable."""

    def __init__(self, tool: str, detail: str):
        super().__init__(f"{tool}: {detail}")
        self.tool = tool
        self.detail = detail


class DatasetError(AegisError):
    pass


class TaskNotFoundError(AegisError):
    pass


class PropertyError(AegisError):
    """A property specification is malformed or cannot be compiled for its target."""


class UnsupportedFeatureError(AegisError):
    """The target uses a feature that Phase 1 cannot model faithfully."""


class LeakageError(AegisError):
    """Ground-truth information was about to reach a blind-mode detector input."""
