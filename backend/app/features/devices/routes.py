from fastapi import APIRouter, Depends
from app.features.auth.dependencies import get_current_user
from app.features.devices.schema import (
    DeviceRegisterRequest,
    DeviceRegisterResponse,
    DeviceAuthenticateResponse,
    DeviceAuthenticateRequest,
)
from app.db.session import get_db
from sqlalchemy.ext.asyncio import AsyncSession
from app.features.devices.service import DeviceService
from app.features.devices.controller import DeviceController
from app.db.models.user import User

router = APIRouter(prefix="/devices")


def get_device_controller(session: AsyncSession = Depends(get_db)) -> DeviceController:
    service = DeviceService(session)
    return DeviceController(service)


@router.post("/register")
async def register_device(
    data: DeviceRegisterRequest,
    controller: DeviceController = Depends(get_device_controller),
    user: User = Depends(get_current_user),
) -> DeviceRegisterResponse:
    return await controller.register_device(data, user.id)


@router.post("/authenticate")
async def authenticate(
    data: DeviceAuthenticateRequest,
    controller: DeviceController = Depends(get_device_controller),
) -> DeviceAuthenticateResponse:
    return await controller.authenticate_device(data)
