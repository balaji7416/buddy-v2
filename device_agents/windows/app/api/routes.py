from fastapi import APIRouter, HTTPException, Request

from buddy_contracts.tools import ToolCall, ToolResult

router = APIRouter()


@router.get("/capabilities")
async def get_capabilities(request: Request):
    registry = request.app.state.registry
    return registry.get_all_definitions()


@router.post("/execute", response_model=ToolResult)
async def execute(call: ToolCall, request: Request):
    registry = request.app.state.registry

    tool = registry.get(call.name)

    if tool is None:
        raise HTTPException(status_code=404, detail=f"Unknown tool: {call.name}")

    return await tool.execute(call)
