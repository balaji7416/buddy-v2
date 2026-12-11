from abc import ABC, abstractmethod

from buddy_contracts.tools import ToolCall, ToolDefinition, ToolResult


class BaseTool(ABC):
    definition: ToolDefinition

    def get_definition(self) -> ToolDefinition:
        return self.definition

    @abstractmethod
    async def execute(self, call: ToolCall) -> ToolResult:
        pass
