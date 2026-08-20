from typing import Dict, List

from app.core.tool import Tool


class ToolRegistry:
    """
    Registry responsible for managing available tools.
    """

    def __init__(self) -> None:
        self._tools: Dict[str, Tool] = {}

    def register(self, tool: Tool) -> None:
        """
        Register a tool using its unique name.
        """
        if tool.name in self._tools:
            raise ValueError(f"Tool '{tool.name}' is already registered.")

        self._tools[tool.name] = tool

    def get(self, name: str) -> Tool:
        """
        Retrieve a registered tool by name.
        """
        if name not in self._tools:
            raise KeyError(f"Tool '{name}' is not registered.")

        return self._tools[name]

    def list_tools(self) -> List[Tool]:
        """
        Return all currently registered tools.
        """
        return list(self._tools.values())

    def unregister(self, name: str) -> None:
        """
        Remove a registered tool by name.
        """
        if name not in self._tools:
            raise KeyError(f"Tool '{name}' is not registered.")

        del self._tools[name]