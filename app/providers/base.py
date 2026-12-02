from typing import Protocol

from app.agent.models import AgentTaskMemory


class LLMProvider(Protocol):
    async def generate(self, memory: AgentTaskMemory) -> str:
        pass
