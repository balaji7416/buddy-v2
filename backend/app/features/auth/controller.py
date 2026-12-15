from app.features.auth.schema import (
    AuthResponse,
    LoginRequest,
    RegisterRequest,
    UserResponse,
)
from app.features.auth.security import create_access_token
from app.features.auth.service import AuthService


class AuthController:
    def __init__(self, service: AuthService):
        self.service = service

    async def register(self, data: RegisterRequest) -> AuthResponse:
        user = await self.service.register_user(
            name=data.name,
            email=str(data.email),
            password=data.password,
        )

        access_token = create_access_token(str(user.id))

        return AuthResponse(
            access_token=access_token,
            user=UserResponse(
                name=user.name,
                email=user.email,
                id=user.id,
            ),
        )

    async def login(self, data: LoginRequest) -> AuthResponse:
        user = await self.service.authenticate_user(
            email=str(data.email),
            password=data.password,
        )

        access_token = create_access_token(str(user.id))

        return AuthResponse(
            access_token=access_token,
            user=UserResponse(
                name=user.name,
                email=user.email,
                id=user.id,
            ),
        )
