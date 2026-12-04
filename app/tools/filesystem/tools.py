from app.tools.filesystem import service
from app.tools.filesystem.definitions import (
    CreateFileArgs,
    CreateFolderArgs,
    RemoveFileArgs,
    RemoveFolderArgs,
    create_file_definition,
    create_folder_definition,
    remove_empty_folder_definition,
    remove_file_definition,
    remove_folder_definition,
)
from app.tools.filesystem.security import resolve_sandbox_path
from app.tools.models import BaseTool, ToolCall, ToolResult


def error_tool_result(call_id: str, message: str) -> ToolResult:
    return ToolResult(
        call_id=call_id,
        success=False,
        data=None,
        message=message,
    )


class CreateFileTool(BaseTool):
    definition = create_file_definition

    async def execute(self, call: ToolCall) -> ToolResult:

        # 1. validate arguments
        args = CreateFileArgs.model_validate(call.args)

        try:
            # 4. execute the operation
            ## filesystem operations are synchronous and blocks, need to handle this later
            requested_path = resolve_sandbox_path(args.path)

            result = service.create_file(
                requested_path,
                args.content,
            )
            return ToolResult(
                call_id=call.id,
                success=True,
                data=result,
                message="File created successfully.",
            )
        except ValueError as exc:
            return error_tool_result(call.id, str(exc))
        except FileExistsError:
            return error_tool_result(
                call.id, "A file already exists at the requested path."
            )
        except FileNotFoundError:
            return error_tool_result(call.id, "The parent directory doesn't exist")
        except PermissionError:
            return error_tool_result(
                call.id, "Permission denied while creating the file."
            )
        except IsADirectoryError:
            return error_tool_result(
                call.id, "The requested file path points to a directory."
            )
        except OSError:
            return error_tool_result(
                call.id, "An unexpected filesystem error occurred."
            )


class CreateFolderTool(BaseTool):
    definition = create_folder_definition

    async def execute(self, call: ToolCall) -> ToolResult:

        # 1. validate args
        args = CreateFolderArgs.model_validate(call.args)

        try:
            requested_path = resolve_sandbox_path(args.path)
            result = service.create_folder(path=requested_path)

            return ToolResult(
                call_id=call.id,
                success=True,
                data=result,
                message="Folder created successfully.",
            )
        except ValueError as exc:
            return error_tool_result(call.id, str(exc))
        except FileExistsError:
            return error_tool_result(
                call.id, "A Folder already exists at the requested path"
            )
        except FileNotFoundError:
            return error_tool_result(call.id, "The parent directory doesn't exist")
        except PermissionError:
            return error_tool_result(
                call.id, "Permission denied while creating the folder."
            )
        except OSError:
            return error_tool_result(call.id, "An unexpcted filesystem error occurred.")


class RemoveFileTool(BaseTool):
    definition = remove_file_definition

    async def execute(self, call: ToolCall) -> ToolResult:

        args = RemoveFileArgs.model_validate(call.args)

        try:
            requested_path = resolve_sandbox_path(args.path)

            result = service.remove_file(requested_path)

            return ToolResult(
                call_id=call.id,
                success=True,
                data=result,
                message="File removed successfully.",
            )
        except ValueError as exc:
            return error_tool_result(call.id, str(exc))
        except FileNotFoundError:
            return error_tool_result(call.id, "The requested file doesn't exist.")
        except PermissionError:
            return error_tool_result(
                call.id, "Permission denied while removing the file."
            )
        except OSError:
            return error_tool_result(call.id, "An unexpected filesytem error occurred.")


class RemoveEmptyFolderTool(BaseTool):
    definition = remove_empty_folder_definition

    async def execute(self, call: ToolCall) -> ToolResult:
        args = RemoveFolderArgs.model_validate(call.args)

        try:
            requested_path = resolve_sandbox_path(args.path)
            result = service.remove_empty_folder(requested_path)

            return ToolResult(
                call_id=call.id,
                success=True,
                data=result,
                message="Empty Folder removed successfully.",
            )
        except ValueError as exc:
            return error_tool_result(call.id, str(exc))
        except FileNotFoundError:
            return error_tool_result(call.id, "The requested folder doesn't exist.")
        except PermissionError:
            return error_tool_result(
                call.id, "Permission denied while removing the folder."
            )
        except OSError:
            return error_tool_result(
                call.id, "An unexpected filesystem error occurred. "
            )


class RemoveFolderTool(BaseTool):
    definition = remove_folder_definition

    async def execute(self, call: ToolCall) -> ToolResult:
        args = RemoveFolderArgs.model_validate(call.args)

        try:
            requested_path = resolve_sandbox_path(args.path)
            result = service.remove_folder(requested_path)

            return ToolResult(
                call_id=call.id,
                success=True,
                data=result,
                message="Folder removed successfully.",
            )
        except ValueError as exc:
            return error_tool_result(call.id, str(exc))
        except FileNotFoundError:
            return error_tool_result(call.id, "The requested folder doesn't exist.")
        except PermissionError:
            return error_tool_result(
                call.id, "Permission denied while removing the folder."
            )
        except OSError:
            return error_tool_result(
                call.id, "An unexpected filesystem error occurred. "
            )
