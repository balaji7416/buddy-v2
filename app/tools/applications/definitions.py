from pydantic import BaseModel, Field

from app.tools.models import ToolDefinition


def create_open_application_definition(
    applications: list[str],
) -> ToolDefinition:
    return ToolDefinition(
        name="open_application",
        description=(
            "Open an installed desktop application. "
            "Choose the application that best matches the user's request."
            f"only choose the best suited canonical names from this {applications}"
        ),
        parameters={
            "type": "object",
            "properties": {
                "name": {
                    "type": "string",
                    "description": "Canonical name of the application.",
                },
                "args": {
                    "type": "array",
                    "default": "empty list",
                    "items": {"type": "string"},
                    "description": "Arguments to pass to the application.",
                },
            },
            "required": ["name"],
        },
    )


def create_close_application_definition(applications: list[str]) -> ToolDefinition:
    return ToolDefinition(
        name="close_application",
        description=(
            "Close a running desktop application. "
            "Choose the application that best matches the user's request."
            f"only choose the best suited canonical names from this {applications}"
        ),
        parameters={
            "type": "object",
            "properties": {
                "name": {
                    "type": "string",
                    "description": "Canonical name of the application.",
                },
            },
            "required": ["name"],
        },
    )


class OpenApplicationArgs(BaseModel):
    name: str
    args: list[str] = Field(default_factory=list)


class CloseApplicationArgs(BaseModel):
    name: str
