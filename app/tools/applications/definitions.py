from pydantic import BaseModel, Field

from app.tools.applications.catalogue import get_available_applications
from app.tools.models import ToolDefinition

open_application_definition = ToolDefinition(
    name="open_application",
    description=(
        "Open an installed desktop application.\n"
        "Choose the best matching application from the available "
        "applications and use its exact canonical name.\n"
        f"Available applications: {', '.join(get_available_applications())}"
    ),
    parameters={
        "type": "object",
        "properties": {
            "name": {
                "type": "string",
                "description": "Canonical name of the appliation to open.",
            },
            "args": {
                "type": "array",
                "description": "arguments to pass to the application.",
            },
        },
        "required": ["name"],
    },
)


class OpenApplicationArgs(BaseModel):
    name: str
    args: list[str] = Field(default=None)
