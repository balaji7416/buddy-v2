from fastapi import APIRouter, Request, Depends
from app.db.models.user import User

from app.features.chat.schema import ChatRequest, ChatResponse
from app.features.auth.dependencies import get_current_user

router = APIRouter()


@router.post("/chat")
async def chat(
    request: ChatRequest, http_request: Request, user: User = Depends(get_current_user)
) -> ChatResponse:
    controller = http_request.app.state.chat_controller
    return await controller.handle_chat(request, user_id=str(user.id))
