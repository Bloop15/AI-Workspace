from app.core.tool import Tool
from app.core.tool_registry import ToolRegistry


class Agent:
    """
    Base abstraction for an AI Workspace agent.

    An agent groups related tools and exposes them
    through its own tool registry.
    """

    def __init__(self, name: str, description: str) -> None:
        self.name = name
        self.description = description
        self._tool_registry = ToolRegistry()

    def register_tool(self, tool: Tool) -> None:
        """
        Register a tool with this agent.
        """
        self._tool_registry.register(tool)

    def get_tool(self, name: str) -> Tool:
        """
        Retrieve one of the agent's registered tools.
        """
        return self._tool_registry.get(name)

    def list_tools(self) -> list[Tool]:
        """
        Return all tools registered with this agent.
        """
        return self._tool_registry.list_tools()

    def unregister_tool(self, name: str) -> None:
        """
        Remove a tool from this agent.
        """
        self._tool_registry.unregister(name)