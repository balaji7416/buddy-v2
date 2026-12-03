import json

from groq import AsyncGroq

from app.agent.models import AgentTaskMemory
from app.core.exceptions import ProviderError
from app.providers.groq.adapter import GroqAdapter
from app.providers.models import LLMResponse
from app.tools.models import ToolDefinition


class GroqProvider:
    def __init__(
        self, api_key: str, model: str, tool_definitions: list[ToolDefinition]
    ):
        self.client = AsyncGroq(api_key=api_key)
        self.model = model
        self.adapter = GroqAdapter()
        self.tools = [
            self.adapter.to_groq_tool_definition(definition)
            for definition in tool_definitions
        ]

    async def generate(self, memory: AgentTaskMemory) -> LLMResponse:
        try:
            messages = self.adapter.to_groq_context(memory)

            response = await self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                tools=self.tools,
                tool_choice="auto",
            )
            response_message = response.choices[0].message
            tool_calls = [
                self.adapter.to_buddy_tool_call(call)
                for call in (response_message.tool_calls or [])
            ]

            text = response_message.content
            if not text and not tool_calls:
                raise ProviderError("Groq returned an empty response")

            return LLMResponse(
                text=text,
                tool_calls=tool_calls,
                provider_data=response_message.model_dump(exclude_none=True),
            )
        except ProviderError:
            raise
        except Exception as exc:
            raise ProviderError("Something went wrong in Groq Provider") from exc

    async def close(self):
        await self.client.close()
