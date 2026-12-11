from typing import Protocol

from app.agent.models import AgentTaskMemory
from app.providers.models import LLMResponse


class LLMProvider(Protocol):
    async def generate(self, memory: AgentTaskMemory) -> LLMResponse:
        pass
