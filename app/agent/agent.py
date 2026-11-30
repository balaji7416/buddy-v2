from app.core.exceptions import AgentError, ProviderError
from app.providers.base import LLMProvider


class Agent:
    async def run(self, message: str, provider: LLMProvider) -> str:
        try:
            return await provider.generate(message)
        except ProviderError:
            raise
        except Exception as exc:
            raise AgentError("something went wrong with Agent") from exc
