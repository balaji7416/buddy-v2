import httpx

from buddy_contracts.tools import ToolCall, ToolDefinition, ToolResult


class DeviceClient:
    def __init__(
        self,
        base_url: str,
        timeout: float = 10.0,
    ):
        self._client = httpx.AsyncClient(
            base_url=base_url.rstrip("/"),
            timeout=timeout,
        )

    async def get_capabilities(self) -> list[ToolDefinition]:
        response = await self._client.get("/capabilities")
        response.raise_for_status()

        return [ToolDefinition.model_validate(item) for item in response.json()]

    async def execute(self, call: ToolCall) -> ToolResult:
        response = await self._client.post(
            "/execute",
            json=call.model_dump(mode="json"),
        )
        response.raise_for_status()
        return ToolResult.model_validate(response.json())

    async def close(self) -> None:
        await self._client.aclose()
