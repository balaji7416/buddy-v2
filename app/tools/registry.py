from app.tools.filesystem.tools import (
    CreateFileTool,
    CreateFolderTool,
    ListDirectoryTool,
    RemoveEmptyFolderTool,
    RemoveFileTool,
    RemoveFolderTool,
    ReadFileTool,
)


class ToolRegistry:
    def __init__(self):
        self._tools = {}

    def register(self, tool):
        self._tools[tool.definition.name] = tool

    def get(self, name):
        return self._tools.get(name)

    def get_all_definitions(self):
        return [tool.definition for tool in self._tools.values()]


registry = ToolRegistry()
registry.register(CreateFileTool())
registry.register(CreateFolderTool())
registry.register(RemoveFileTool())
registry.register(RemoveEmptyFolderTool())
registry.register(RemoveFolderTool())
registry.register(ListDirectoryTool())
registry.register(ReadFileTool())
