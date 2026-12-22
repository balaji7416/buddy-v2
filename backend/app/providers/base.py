from typing import Protocol

from app.agent.models import AgentTaskMemory
from app.providers.models import LLMResponse
from buddy_contracts.tools import ToolDefinition


class LLMProvider(Protocol):
    async def generate(
        self,
        memory: AgentTaskMemory,
        tool_definitions: list[ToolDefinition],
    ) -> LLMResponse:
        pass
