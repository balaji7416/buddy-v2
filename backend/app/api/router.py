from app.api.routes import chat, health
from fastapi import APIRouter

router = APIRouter()

all_routers = [chat.router, health.router]

for r in all_routers:
    router.include_router(r)
