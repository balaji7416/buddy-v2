from app.tools.applications import service
from app.tools.applications.catalogue import APP_CATALOGUE
from app.tools.applications.definitions import (
    OpenApplicationArgs,
    open_application_definition,
)
from app.tools.models import BaseTool, ToolCall, ToolDefinition, ToolResult


class OpenApplicationTool(BaseTool):
    definition = open_application_definition

    async def execute(self, call: ToolCall) -> ToolResult:
        try:
            args = OpenApplicationArgs.model_validate(call.args)
            app_path = APP_CATALOGUE.get(args.name, None)

            print(f"args: {args}")
            print(f"path: {app_path}")

            if app_path is None:
                return ToolResult(
                    success=False,
                    call_id=call.id,
                    data=None,
                    message=f"Application '{args.name}' is not available.",
                )
            result = service.open_application(path=app_path, args=args.args)

            return ToolResult(
                call_id=call.id,
                success=True,
                data=result,
                message="application opened successfully.",
            )
        except Exception as exc:
            return ToolResult(
                call_id=call.id, success=False, data=None, message=str(exc)
            )
