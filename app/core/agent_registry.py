from typing import Dict, List

from app.core.agent import Agent


class AgentRegistry:
    """
    Registry responsible for managing available agents.
    """

    def __init__(self) -> None:
        self._agents: Dict[str, Agent] = {}

    def register(self, agent: Agent) -> None:
        """
        Register an agent using its unique name.
        """
        if agent.name in self._agents:
            raise ValueError(f"Agent '{agent.name}' is already registered.")

        self._agents[agent.name] = agent

    def get(self, name: str) -> Agent:
        """
        Retrieve a registered agent by name.
        """
        if name not in self._agents:
            raise KeyError(f"Agent '{name}' is not registered.")

        return self._agents[name]

    def list_agents(self) -> List[Agent]:
        """
        Return all currently registered agents.
        """
        return list(self._agents.values())

    def unregister(self, name: str) -> None:
        """
        Remove a registered agent by name.
        """
        if name not in self._agents:
            raise KeyError(f"Agent '{name}' is not registered.")

        del self._agents[name]