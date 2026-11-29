from fastapi import APIRouter, Request

from app.api.schema.chat import ChatRequest, ChatResponse

# from app.controllers.chat_controller import chat_controller

router = APIRouter()


@router.post("/chat")
async def chat(request: ChatRequest, http_request: Request) -> ChatResponse:
    controller = http_request.app.state.chat_controller
    return await controller.handle_chat(request)
