import pytest

from app.core.agent import Agent
from app.core.agent_registry import AgentRegistry
from app.core.orchestrator import Orchestrator
from app.core.tool import Tool
from app.core.tool_registry import ToolRegistry


class TestTool(Tool):
    @property
    def name(self) -> str:
        return "test_tool"

    @property
    def description(self) -> str:
        return "A test tool."

    def execute(self, **kwargs):
        return f"Hello, {kwargs['name']}!"


def test_tool_registry_register_and_get():
    registry = ToolRegistry()
    tool = TestTool()

    registry.register(tool)

    assert registry.get("test_tool") is tool


def test_tool_registry_list_tools():
    registry = ToolRegistry()
    tool = TestTool()

    registry.register(tool)

    tools = registry.list_tools()

    assert len(tools) == 1
    assert tools[0] is tool


def test_tool_registry_unregister():
    registry = ToolRegistry()
    tool = TestTool()

    registry.register(tool)
    registry.unregister("test_tool")

    assert registry.list_tools() == []


def test_tool_registry_rejects_duplicate_tools():
    registry = ToolRegistry()
    tool = TestTool()

    registry.register(tool)

    with pytest.raises(ValueError):
        registry.register(tool)


def test_tool_registry_rejects_unknown_tool():
    registry = ToolRegistry()

    with pytest.raises(KeyError):
        registry.get("unknown_tool")


def test_agent_register_and_get_tool():
    agent = Agent(
        name="test_agent",
        description="A test agent.",
    )

    tool = TestTool()
    agent.register_tool(tool)

    assert agent.get_tool("test_tool") is tool


def test_agent_list_tools():
    agent = Agent(
        name="test_agent",
        description="A test agent.",
    )

    agent.register_tool(TestTool())

    assert len(agent.list_tools()) == 1
    assert agent.list_tools()[0].name == "test_tool"


def test_agent_unregister_tool():
    agent = Agent(
        name="test_agent",
        description="A test agent.",
    )

    agent.register_tool(TestTool())
    agent.unregister_tool("test_tool")

    assert agent.list_tools() == []


def test_agent_registry_register_and_get():
    registry = AgentRegistry()

    agent = Agent(
        name="test_agent",
        description="A test agent.",
    )

    registry.register(agent)

    assert registry.get("test_agent") is agent


def test_agent_registry_list_agents():
    registry = AgentRegistry()

    agent = Agent(
        name="test_agent",
        description="A test agent.",
    )

    registry.register(agent)

    agents = registry.list_agents()

    assert len(agents) == 1
    assert agents[0] is agent


def test_agent_registry_unregister():
    registry = AgentRegistry()

    agent = Agent(
        name="test_agent",
        description="A test agent.",
    )

    registry.register(agent)
    registry.unregister("test_agent")

    assert registry.list_agents() == []


def test_agent_registry_rejects_duplicate_agents():
    registry = AgentRegistry()

    agent = Agent(
        name="test_agent",
        description="A test agent.",
    )

    registry.register(agent)

    with pytest.raises(ValueError):
        registry.register(agent)


def test_agent_registry_rejects_unknown_agent():
    registry = AgentRegistry()

    with pytest.raises(KeyError):
        registry.get("unknown_agent")


def test_orchestrator_executes_tool_through_agent():
    agent = Agent(
        name="test_agent",
        description="A test agent.",
    )

    agent.register_tool(TestTool())

    agent_registry = AgentRegistry()
    agent_registry.register(agent)

    orchestrator = Orchestrator(agent_registry)

    result = orchestrator.execute(
        agent_name="test_agent",
        tool_name="test_tool",
        name="Samanth",
    )

    assert result == "Hello, Samanth!"