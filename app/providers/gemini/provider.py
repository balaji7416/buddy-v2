from google import genai
from google.genai import errors

from app.core.exceptions import (
    ProviderError,
    ProviderTimeoutError,
    ProviderUnavailableError,
)


class GeminiProvider:
    def __init__(self, api_key: str, model: str):
        self.client = genai.Client(api_key=api_key).aio
        self.model = model

    async def generate(self, message: str) -> str:
        try:
            response = await self.client.models.generate_content(
                model=self.model, contents=message
            )
        except TimeoutError as exc:
            raise ProviderTimeoutError("Gemini request timed out") from exc
        except errors.APIError as exc:
            status = getattr(exc, "status_code", None)
            if status in (503,):
                raise ProviderUnavailableError(
                    "Gemini is currently unavailable"
                ) from exc
            raise ProviderError("Gemini API request failed") from exc
        except Exception as exc:
            raise ProviderError("Unexpected Gemini provider error") from exc

        text = response.text
        if not text:
            raise ProviderError("Gemini returned an empty response")
        return text

    async def close(self):
        await self.client.aclose()
