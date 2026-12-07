from abc import ABC, abstractmethod
from typing import Any

from pydantic import BaseModel, Field


class ToolDefinition(BaseModel):
    name: str
    description: str
    parameters: dict[str, Any] = Field(
        default_factory=lambda: {
            "type": "object",
            "properties": {},
        }
    )


class ToolCall(BaseModel):
    id: str
    name: str
    args: dict[str, Any]


class ToolResult(BaseModel):
    call_id: str
    success: bool
    data: dict[str, Any] | None = None
    message: str


class BaseTool(ABC):
    definition: ToolDefinition

    def get_definition(self) -> ToolDefinition:
        return self.definition

    @abstractmethod
    async def execute(self, call: ToolCall) -> ToolResult:
        pass
