from app.tools.base import BaseTool
from app.tools.filesystem import service
from app.tools.filesystem.definitions import (
    CreateFileArgs,
    CreateFolderArgs,
    ListDirectoryArgs,
    ReadFileArgs,
    RemoveFileArgs,
    RemoveFolderArgs,
    create_file_definition,
    create_folder_definition,
    list_directory_definition,
    read_file_definition,
    remove_empty_folder_definition,
    remove_file_definition,
    remove_folder_definition,
)
from app.tools.filesystem.security import resolve_sandbox_path
from buddy_contracts.tools import ToolCall, ToolResult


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


class ListDirectoryTool(BaseTool):
    definition = list_directory_definition

    async def execute(self, call: ToolCall) -> ToolResult:
        args = ListDirectoryArgs.model_validate(call.args)

        try:
            requested_path = resolve_sandbox_path(args.path)
            if not requested_path.is_dir():
                raise NotADirectoryError(f"{requested_path} is not a directory")
            result = service.list_directory(
                requested_path, args.include_hidden, args.recursive
            )
            return ToolResult(
                call_id=call.id,
                success=True,
                data=result,
                message="Directory contents listed successfully.",
            )
        except ValueError as exc:
            return error_tool_result(call.id, str(exc))
        except NotADirectoryError:
            return error_tool_result(call.id, "The requested path is not a directory.")
        except OSError:
            return error_tool_result(
                call.id, "An unexpected filesystem error occurred."
            )


class ReadFileTool(BaseTool):
    definition = read_file_definition

    async def execute(self, call: ToolCall) -> ToolResult:
        try:
            args = ReadFileArgs.model_validate(call.args)
            requested_path = resolve_sandbox_path(args.path)
            print("TOOL CALL ARGS:", call.args)
            print("END LINE: ", args.end_line)

            result = service.read_file(
                path=requested_path,
                start_line=args.start_line,
                end_line=args.end_line,
            )

            print(f"result: {result}")

            return ToolResult(
                call_id=call.id,
                success=True,
                data=result,
                message="File read successfully.",
            )

        except ValueError as exc:
            return error_tool_result(call.id, str(exc))
        except UnicodeDecodeError:
            return error_tool_result(call.id, "The file is not alid UTF-8 text.")
        except FileNotFoundError:
            return error_tool_result(call.id, "The requested file was not found.")
        except IsADirectoryError:
            return error_tool_result(
                call.id, "The requested path is a directory, not a file."
            )
        except OSError:
            return error_tool_result(
                call.id, "An unexpected filesystem error occurred."
            )
