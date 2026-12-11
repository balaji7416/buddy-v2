from app.agent.models import AgentTaskMemory
from app.core.exceptions import (
    ProviderError,
    ProviderTimeoutError,
    ProviderUnavailableError,
)
from app.providers.gemini.adapter import adapter
from app.providers.models import LLMResponse
from buddy_contracts.tools import ToolDefinition
from google import genai
from google.genai import errors


class GeminiProvider:
    def __init__(
        self, api_key: str, model: str, tool_definitions: list[ToolDefinition]
    ):

        self.client = genai.Client(api_key=api_key).aio
        self.model = model

        declarations = [
            adapter.to_gemini_tool_definition(definition)
            for definition in tool_definitions
        ]

        self.tools = (
            [genai.types.Tool(function_declarations=declarations)]
            if declarations
            else []
        )

    async def generate(self, memory: AgentTaskMemory) -> LLMResponse:
        try:
            contents = adapter.to_gemini_contents(memory)

            response = await self.client.models.generate_content(
                model=self.model,
                contents=contents,
                config=genai.types.GenerateContentConfig(
                    tools=self.tools,
                ),
            )

            tool_calls = [
                adapter.to_buddy_tool_call(call)
                for call in response.function_calls or []
            ]
            content = response.candidates[0].content

            text = "".join(
                part.text for part in content.parts or [] if part.text is not None
            )
            if not text and not tool_calls:
                raise ProviderError("Gemini returned an empty response.")
            return LLMResponse(
                text=text,
                tool_calls=tool_calls,
                provider_data=response.candidates[0].content,
            )

        except TimeoutError as exc:
            raise ProviderTimeoutError("Gemini request timed out") from exc
        except errors.APIError as exc:
            status = getattr(exc, "code", None)
            if status in (503,):
                raise ProviderUnavailableError(
                    "Gemini is currently unavailable"
                ) from exc
            raise ProviderError("Gemini API request failed") from exc
        except ProviderError:
            raise
        except Exception as exc:
            raise ProviderError("Unexpected Gemini provider error") from exc

    async def close(self):
        await self.client.aclose()
