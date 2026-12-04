from pydantic import BaseModel

from app.tools.models import ToolDefinition

create_file_definition = ToolDefinition(
    name="create_file",
    description=(
        "Create a file inside the sandbox. "
        "Relative paths are resolved from the sandbox root. "
        "Absolute paths must point inside the sandbox. "
        "Do not include the sandbox directory name in relative paths."
    ),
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

create_folder_definition = ToolDefinition(
    name="create_folder",
    description=(
        "Create a folder inside the sandbox "
        "Relative paths are resolved from the sandbox root. "
        "Absolute paths must point inside the sandbox. "
        "Do not include the sandbox directory name in relative paths."
    ),
    parameters={
        "type": "object",
        "properties": {
            "path": {"type": "string", "description": "Destination folder path"}
        },
        "required": ["path"],
    },
)

remove_file_definition = ToolDefinition(
    name="remove_file",
    description=(
        "Removes a file inside the sandbox. "
        "Relative paths are resolved from the sandbox root. "
        "Absolute paths must point inside the sandbox. "
        "Do not include the sandbox directory name in relative paths."
    ),
    parameters={
        "type": "object",
        "properties": {
            "path": {
                "type": "string",
                "description": "path to the file needs to be removed",
            }
        },
        "required": ["path"],
    },
)

remove_empty_folder_definition = ToolDefinition(
    name="remove_empty_folder",
    description=(
        "Remove an empty folder inside the sandbox. "
        "Relative paths are resolved from the sandbox root."
        "Absolute paths must point inside the sandbox. "
        "Do not include the sandbox directory name in relative paths. "
        "Fails if the folder contains files or subfolders. "
        "Use remove_folder for recursive deletion."
    ),
    parameters={
        "type": "object",
        "properties": {
            "path": {
                "type": "string",
                "description": "path to the Folder that needs to be removed",
            }
        },
        "required": ["path"],
    },
)

remove_folder_definition = ToolDefinition(
    name="remove_folder",
    description=(
        "Recursively remove a folder and all its contents inside the sandbox. "
        "including nested folders and files. This is destructive. "
        "Relative paths are resolved from the sandbox root. "
        "Absolute paths must point inside the sandbox. "
        "Do not include the sandbox directory name in relative paths."
    ),
    parameters={
        "type": "object",
        "properties": {
            "path": {
                "type": "string",
                "description": "path to the Folder that needs to be removed.",
            }
        },
        "required": ["path"],
    },
)


class CreateFileArgs(BaseModel):
    path: str
    content: str


class CreateFolderArgs(BaseModel):
    path: str


class RemoveFileArgs(BaseModel):
    path: str


class RemoveFolderArgs(BaseModel):
    path: str
