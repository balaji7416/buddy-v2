from fastapi import APIRouter

from app.features.chat import routes as chat

router = APIRouter()

all_routers = [chat.router]

for r in all_routers:
    router.include_router(r)


@router.get("/health")
async def health_check():
    return {"status": "ok"}
