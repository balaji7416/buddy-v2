from pydantic import BaseModel

from app.tools.models import ToolDefinition

create_file_definition = ToolDefinition(
    name="create_file",
    description="Create a text file in an allowed directory",
    parameters={
        "type": "object",
        "properties": {
            "path": {"type": "string", "description": "Destination file path"},
            "content": {
                "type": "string",
                "description": "Content to write into the file",
            },
        },
        "required": ["path", "content"],
    },
)


class CreateFileArgs(BaseModel):
    path: str
    content: str
