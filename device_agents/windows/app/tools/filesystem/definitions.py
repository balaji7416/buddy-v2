from buddy_contracts.tools import ToolDefinition
from pydantic import BaseModel, Field

sand_box_description_rule = (
    "Relative paths are resolved from the sandbox root. "
    "Absolute paths must point inside the sandbox. "
    "Do not include the sandbox directory name in relative paths."
)
create_file_definition = ToolDefinition(
    name="create_file",
    description=("Create a file inside the sandbox. " + sand_box_description_rule),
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
    description="Create a folder inside the sandbox " + sand_box_description_rule,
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
    description=("Remove a file inside the sandbox. " + sand_box_description_rule),
    parameters={
        "type": "object",
        "properties": {
            "path": {
                "type": "string",
                "description": "path to the file to remove",
            }
        },
        "required": ["path"],
    },
)

remove_empty_folder_definition = ToolDefinition(
    name="remove_empty_folder",
    description=(
        "Remove an empty folder inside the sandbox. "
        "Fails if the folder contains files or subfolders. "
        "Use remove_folder for recursive deletion." + sand_box_description_rule
    ),
    parameters={
        "type": "object",
        "properties": {
            "path": {
                "type": "string",
                "description": "Path to the Folder that needs to be removed",
            }
        },
        "required": ["path"],
    },
)

remove_folder_definition = ToolDefinition(
    name="remove_folder",
    description=(
        "Recursively remove a folder and all its contents inside the sandbox. "
        "The sandbox folder itself cannot be removed."
        "including nested folders and files. This is destructive. "
        + sand_box_description_rule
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

list_directory_definition = ToolDefinition(
    name="list_directory",
    description=(
        "List files and directories inside a sandbox directory. "
        "By default, only list immediate children. "
        "Set recursive to true to include nested contents. "
        "Set include_hidden to true to include hidden entries "
        "such as .git and .env. " + sand_box_description_rule
    ),
    parameters={
        "type": "object",
        "properties": {
            "path": {
                "type": "string",
                "description": "Directory path to inspect. ",
            },
            "recursive": {
                "type": "boolean",
                "description": "Whether to recursively list nested directories. ",
            },
            "include_hidden": {
                "type": "boolean",
                "description": "Whether to include hidden files and directories. ",
            },
        },
        "required": ["path"],
    },
)


read_file_definition = ToolDefinition(
    name="read_file",
    description=(
        "Read the contents of a UTF-8 text file. "
        "Only text files are supported. "
        "Binary files such as images, audio, and videos "
        "cannot be read using this tool. " + sand_box_description_rule
    ),
    parameters={
        "type": "object",
        "properties": {
            "path": {
                "type": "string",
                "description": "Path to the file to read. ",
            },
            "start_line": {
                "type": "integer",
                "minimum": 1,
                "description": "Starting line number (1-indexed). Defaults to 1.",
            },
            "end_line": {
                "type": "integer",
                "minimum": 1,
                "description": "Ending line number (inclusive). Defaults to the last line.",
            },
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


class ListDirectoryArgs(BaseModel):
    path: str
    recursive: bool = False
    include_hidden: bool = False


class ReadFileArgs(BaseModel):
    path: str
    start_line: int = Field(default=1, ge=1)
    end_line: int | None = Field(default=None, ge=1)
