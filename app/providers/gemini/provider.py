from google import genai


class GeminiProvider:
    def __init__(self, api_key: str, model: str):
        self.client = genai.Client(api_key=api_key).aio
        self.model = model

    async def generate(self, message: str) -> str:
        response = await self.client.models.generate_content(
            model=self.model, contents=message
        )
        if response.text is None:
            return "Gemini generated not response"
        return response.text

    async def close(self):
        await self.client.aclose()
