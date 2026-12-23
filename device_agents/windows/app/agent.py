import json

from buddy_contracts.tools import ToolCall, ToolResult
from websockets.asyncio.client import connect

from app.tools.registry import ToolRegistry


class WindowsAgent:
    def __init__(
        self,
        backend_url: str,
        device_token: str,
        registry: ToolRegistry,
    ):
        self.backend_url = backend_url
        self.device_token = device_token
        self.registry = registry

    async def connect(self):
        headers = {
            "Authorization": f"Bearer {self.device_token}",
        }

        async with connect(
            self.backend_url,
            additional_headers=headers,
        ) as websocket:
            print("agent connected to buddy server")
            await websocket.send(
                json.dumps(
                    {
                        "type": "capabilities",
                        "tools": [
                            definition.model_dump(mode="json")
                            for definition in self.registry.get_all_definitions()
                        ],
                    }
                )
            )

            async for message in websocket:
                await self._handle_message(websocket, message)

    async def _handle_message(self, websocket, message: str):
        payload = json.loads(message)

        if payload.get("type") != "execute":
            print(f"invalid type: {payload.get('type')}")
            return

        call = ToolCall.model_validate(payload["call"])

        try:
            tool = self.registry.get(call.name)
            if tool is None:
                raise ValueError(f"Unknown tool: {call.name}")

            else:
                result = await tool.execute(call)
        except Exception as exc:
            result = ToolResult(
                call_id=call.id,
                success=False,
                data=None,
                message=str(exc),
            )
        await websocket.send(
            json.dumps(
                {
                    "type": "tool_result",
                    "result": result.model_dump(mode="json"),
                }
            )
        )
