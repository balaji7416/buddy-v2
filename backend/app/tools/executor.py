from buddy_contracts.tools import ToolCall, ToolResult

from app.devices.manager import DeviceManager


class ToolExecutor:
    def __init__(self, device_manager: DeviceManager):
        self.device_manager = device_manager

    async def execute(
        self,
        calls: list[ToolCall],
        user_id: str,
    ) -> list[ToolResult]:
        results = []

        for call in calls:
            provider = self.device_manager.get_tool_provider(
                user_id=user_id,
                tool_name=call.name,
            )

            if provider is None:
                results.append(
                    ToolResult(
                        call_id=call.id,
                        success=False,
                        data=None,
                        message=f"Unknown tool: {call.name}",
                    )
                )
                continue

            device, _ = provider

            try:
                result = await device.client.execute(call)
                results.append(result)
            except Exception as exc:
                results.append(
                    ToolResult(
                        call_id=call.id,
                        success=False,
                        data=None,
                        message=f"Device execution failed: {exc}",
                    )
                )

        return results
