from typing import Any

from app.core.agent import Agent
from app.core.agent_registry import AgentRegistry
from app.core.tool import Tool


class Orchestrator:
    """
    Coordinates the execution of tools through agents.
    """

    def __init__(self, agent_registry: AgentRegistry) -> None:
        self._agent_registry = agent_registry

    def execute(self, agent_name: str, tool_name: str, **kwargs: Any,) -> Any:
        """
        Find an agent, retrieve one of its tools, and execute it.
        """
        agent: Agent = self._agent_registry.get(agent_name)
        tool: Tool = agent.get_tool(tool_name)

        return tool.execute(**kwargs)