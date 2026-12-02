from pydantic import BaseModel, Field

from app.providers.models import LLMResponse
from app.tools.models import ToolResult


class AgentMemoryEntry(BaseModel):
    response: LLMResponse
    tool_results: list[ToolResult] = Field(default_factory=list)


class AgentTaskMemory(BaseModel):
    request: str
    entries: list[AgentMemoryEntry] = Field(default_factory=list)

    def add_memory(self, entry: AgentMemoryEntry) -> None:
        self.entries.append(entry)
