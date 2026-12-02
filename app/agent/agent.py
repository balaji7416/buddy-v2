from app.agent.models import AgentMemoryEntry, AgentTaskMemory
from app.core.exceptions import AgentError, ProviderError
from app.providers.base import LLMProvider


class Agent:
    def __init__(self, tool_executor, max_iterations: int = 10):
        self.tool_executor = tool_executor
        self.max_iterations = max_iterations

    async def run(self, message: str, provider: LLMProvider) -> str:
        memory = AgentTaskMemory(request=message)
        try:
            for _ in range(self.max_iterations):
                # 1. get response from current context
                response = await provider.generate(memory=memory)

                # 2. execute the requested tools, if any
                tool_results = []
                if response.tool_calls:
                    tool_results = await self.tool_executor.execute(response.tool_calls)

                # 3. record this interaction
                memory.add_memory(
                    AgentMemoryEntry(
                        response=response,
                        tool_results=tool_results,
                    )
                )

                # 4. if no more tool calls, return the final response
                if not response.tool_calls:
                    if response.text is None:
                        raise AgentError("Agent received an empty final response.")
                    return response.text

            raise AgentError("Maximum agent iterations exceeded.")

        except (ProviderError, AgentError):
            raise
        except Exception as exc:
            raise AgentError("something went wrong with Agent") from exc
