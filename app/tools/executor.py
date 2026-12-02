from app.tools.models import ToolCall, ToolResult


class ToolExecutor:
    def __init__(self, registry):
        self.registry = registry

    async def execute(self, calls: list[ToolCall]) -> list[ToolResult]:
        results = []

        for call in calls:
            tool = self.registry.get(call.name)
            if tool is None:
                results.append(
                    ToolResult(
                        call_id=call.id,
                        success=False,
                        data=None,
                        message=f"Uknown tool: {call.name}",
                    )
                )
                continue
            response = await tool.execute(call)
            results.append(response)

        return results
