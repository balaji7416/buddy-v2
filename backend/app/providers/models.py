from typing import Any

from buddy_contracts.tools import ToolCall
from pydantic import BaseModel, Field


class LLMResponse(BaseModel):
    text: str | None = None
    tool_calls: list[ToolCall] = Field(default_factory=list)
    provider_data: Any | None = None
