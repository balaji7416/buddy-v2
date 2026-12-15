import uuid

from app.core.exceptions import (
    EmailAlreadyRegisteredError,
    InvalidCredentialsError,
    UserNotFoundError,
)
from app.db.models.user import User
from app.features.auth.security import hash_password, verify_password
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession


class AuthService:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def register_user(self, name: str, email: str, password: str) -> User:
        existing_user = await self.get_user_by_email(email)

        if existing_user:
            raise EmailAlreadyRegisteredError(
                "An account with this email already exists."
            )
        user = User(
            name=name,
            email=email,
            password_hash=hash_password(password),
        )

        self.session.add(user)

        try:
            await self.session.commit()
            await self.session.refresh(user)
        except IntegrityError as exc:
            await self.session.rollback()
            raise EmailAlreadyRegisteredError(
                "An account with this email already exists."
            ) from exc

        return user

    async def authenticate_user(self, email: str, password: str) -> User:
        user = await self.get_user_by_email(email)

        if not user:
            raise UserNotFoundError("User not found.")

        if not verify_password(password, user.password_hash):
            raise InvalidCredentialsError("Invalid email or password.")

        return user

    async def get_user_by_email(self, email: str) -> User | None:
        result = await self.session.execute(select(User).where(User.email == email))
        return result.scalar_one_or_none()

    async def get_user_by_id(self, id: uuid.UUID) -> User | None:
        return await self.session.get(User, id)
