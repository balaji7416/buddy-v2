from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models.user import User
from app.db.session import get_db
from app.features.auth.controller import AuthController
from app.features.auth.dependencies import get_current_user
from app.features.auth.schema import (
    AuthResponse,
    LoginRequest,
    RegisterRequest,
    UserResponse,
)
from app.features.auth.service import AuthService

router = APIRouter(prefix="/auth", tags=["Authentication"])


def get_auth_controller(
    session: AsyncSession = Depends(get_db),
) -> AuthController:
    service = AuthService(session)
    return AuthController(service)


@router.post("/register", response_model=AuthResponse, status_code=201)
async def register(
    data: RegisterRequest, controller: AuthController = Depends(get_auth_controller)
):
    return await controller.register(data)


@router.post("/login", response_model=AuthResponse)
async def login(
    data: LoginRequest,
    controller: AuthController = Depends(get_auth_controller),
):
    return await controller.login(data)


@router.get("/me", response_model=UserResponse)
async def get_current_user(user: User = Depends(get_current_user)):
    return user
