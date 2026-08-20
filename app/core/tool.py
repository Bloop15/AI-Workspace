from abc import ABC, abstractmethod
from typing import Any


class Tool(ABC):
    """
    Base abstraction for every executable capability
    available to AI Workspace.
    """

    @property
    @abstractmethod
    def name(self) -> str:
        """Unique name used to identify the tool."""
        pass

    @property
    @abstractmethod
    def description(self) -> str:
        """Human-readable description of what the tool does."""
        pass

    @abstractmethod
    def execute(self, **kwargs: Any) -> Any:
        """
        Execute the tool with the supplied arguments.

        Concrete tools must implement this method.
        """
        pass