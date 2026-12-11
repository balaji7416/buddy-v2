from app.tools.applications.manager import (
    ApplicationManager,
    WindowsApplicationDiscovery,
)
from app.tools.applications.tools import CloseApplicationTool, OpenApplicationTool
from app.tools.filesystem.tools import (
    CreateFileTool,
    CreateFolderTool,
    ListDirectoryTool,
    ReadFileTool,
    RemoveEmptyFolderTool,
    RemoveFileTool,
    RemoveFolderTool,
)


class ToolRegistry:
    def __init__(self):
        self._tools = {}

    def register(self, tool):
        self._tools[tool.get_definition().name] = tool

    def get(self, name):
        return self._tools.get(name)

    def get_all_definitions(self):
        return [tool.get_definition() for tool in self._tools.values()]


def create_registry():
    registry = ToolRegistry()
    registry.register(CreateFileTool())
    registry.register(CreateFolderTool())
    registry.register(RemoveFileTool())
    registry.register(RemoveEmptyFolderTool())
    registry.register(RemoveFolderTool())
    registry.register(ListDirectoryTool())
    registry.register(ReadFileTool())

    application_discovery = WindowsApplicationDiscovery()
    application_manager = ApplicationManager(application_discovery)
    application_manager.initialize()

    registry.register(OpenApplicationTool(application_manager))
    registry.register(CloseApplicationTool(application_manager))

    return registry
