from fastapi import APIRouter, Request

from app.features.chat.schema import ChatRequest, ChatResponse

router = APIRouter()


@router.post("/chat")
async def chat(request: ChatRequest, http_request: Request) -> ChatResponse:
    controller = http_request.app.state.chat_controller
    return await controller.handle_chat(request)
