from fastapi import APIRouter

from app.features.chat import routes as chat
from app.features.auth import router as auth
from app.features.devices import routes as device

router = APIRouter()

all_routers = [chat.router, auth.router, device.router]

for r in all_routers:
    router.include_router(r)


@router.get("/health")
async def health_check():
    return {"status": "ok"}
