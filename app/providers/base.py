from typing import Protocol


class LLMProvider(Protocol):
    async def generate(self, message: str) -> str:
        pass
