from app.providers.base import LLMProvider


class Agent:
    async def run(self, message: str, provider: LLMProvider) -> str:
        return await provider.generate(message)
