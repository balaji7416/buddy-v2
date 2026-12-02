from pathlib import Path

from app.tools.filesystem import service
from app.tools.filesystem.definitions import CreateFileArgs, create_file_definition
from app.tools.models import BaseTool, ToolCall, ToolResult

PROJECT_ROOT = Path(__file__).resolve().parents[3]
ALLOWED_DIRECTORIES = [
    Path.home() / "Documents",
    Path.home() / "Desktop",
    PROJECT_ROOT,
]


class CreateFileTool(BaseTool):
    definition = create_file_definition

    async def execute(self, call: ToolCall) -> ToolResult:

        # 1. validate arguments
        args = CreateFileArgs.model_validate(call.args)

        # 2. resolve requested path
        requested_path = Path(args.path).expanduser().resolve()

        # 3. check whether destination is allowed
        allowed = any(
            requested_path.is_relative_to(directory.resolve())
            for directory in ALLOWED_DIRECTORIES
        )

        if not allowed:
            return ToolResult(
                call_id=call.id,
                success=False,
                data=None,
                message="Permission denied: path is outside allowed directories.",
            )

        # 4. execute the operation
        ## filesystem operations are synchronous and blocks, need to handle this later
        result = service.create_file(
            requested_path,
            args.content,
        )

        # 5. construct tool result
        return ToolResult(
            call_id=call.id,
            success=True,
            data=result,
            message="File created successfully.",
        )
