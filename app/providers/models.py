from typing import Any

from pydantic import BaseModel, Field

from app.tools.models import ToolCall


class LLMResponse(BaseModel):
    text: str | None = None
    tool_calls: list[ToolCall] = Field(default_factory=list)
    provider_data: Any | None = None
