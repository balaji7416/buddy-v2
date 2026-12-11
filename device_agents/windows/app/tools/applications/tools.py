import asyncio

from app.tools.applications import service
from app.tools.applications.definitions import (
    CloseApplicationArgs,
    OpenApplicationArgs,
    create_close_application_definition,
    create_open_application_definition,
)
from app.tools.applications.manager import ApplicationManager
from app.tools.base import BaseTool
from buddy_contracts.tools import ToolCall, ToolDefinition, ToolResult


class OpenApplicationTool(BaseTool):
    def __init__(self, manager: ApplicationManager):
        self._manager = manager

    def get_definition(self) -> ToolDefinition:
        applications = [app.name for app in self._manager.list_all()]
        return create_open_application_definition(applications)

    async def execute(self, call: ToolCall) -> ToolResult:
        try:
            args = OpenApplicationArgs.model_validate(call.args)
            application = self._manager.get(args.name)

            # refresh once if application not found
            if application is None:
                self._manager.refresh()
                application = self._manager.get(args.name)

            if application is None:
                return ToolResult(
                    success=False,
                    call_id=call.id,
                    data=None,
                    message=f"Application '{args.name}' is not available.",
                )
            result = await asyncio.to_thread(
                service.open_application, path=application.executable, args=args.args
            )

            return ToolResult(
                call_id=call.id,
                success=True,
                data=result,
                message="application opened successfully.",
            )
        except Exception as exc:
            return ToolResult(
                call_id=call.id,
                success=False,
                data=None,
                message=str(exc),
            )


class CloseApplicationTool(BaseTool):
    def __init__(self, manager: ApplicationManager):
        self._manager = manager

    def get_definition(self) -> ToolDefinition:
        applications = [app.name for app in self._manager.list_all()]
        return create_close_application_definition(applications)

    async def execute(self, call: ToolCall) -> ToolResult:
        try:
            args = CloseApplicationArgs.model_validate(call.args)
            application = self._manager.get(args.name)

            # refresh once if application not found
            if application is None:
                self._manager.refresh()
                application = self._manager.get(args.name)

            if application is None:
                return ToolResult(
                    success=False,
                    call_id=call.id,
                    data=None,
                    message=f"Application '{args.name}' is not available.",
                )
            result = await asyncio.to_thread(
                service.close_application,
                path=application.executable,
            )

            return ToolResult(
                call_id=call.id,
                success=result["status"] == "termination_requested",
                data=result,
                message=result["message"],
            )

        except Exception as exc:
            return ToolResult(
                call_id=call.id,
                success=False,
                data=None,
                message=str(exc),
            )
