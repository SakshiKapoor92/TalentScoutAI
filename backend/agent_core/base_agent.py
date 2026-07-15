from backend.agent_core.memory import AgentMemory
from backend.agent_core.tool_registry import ToolRegistry


class BaseAgent:
    """
    Base class for all AI Agents.
    """

    def __init__(self):
        self.memory = AgentMemory()
        self.tools = ToolRegistry()

    def think(self, message: dict):
        """
        Every agent will override this.
        """
        raise NotImplementedError("Agent must implement think()")