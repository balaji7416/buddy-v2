from app.features.devices.service import DeviceService
import uuid
from app.features.devices.schema import (
    DeviceRegisterRequest,
    DeviceRegisterResponse,
    DeviceAuthenticateRequest,
    DeviceAuthenticateResponse,
)
from app.features.auth.security import create_access_token
from app.db.models.device import Device
from datetime import timedelta


class DeviceController:
    def __init__(self, service: DeviceService):
        self.service = service

    async def register_device(
        self, data: DeviceRegisterRequest, user_id: uuid.UUID
    ) -> DeviceRegisterResponse:
        device, credential = await self.service.register_device(
            user_id=user_id,
            name=data.name,
            platform=data.platform,
        )

        return DeviceRegisterResponse(
            id=device.id,
            name=device.name,
            platform=device.platform,
            credential=credential,
        )

    async def authenticate_device(
        self,
        data: DeviceAuthenticateRequest,
    ) -> DeviceAuthenticateResponse:
        device: Device = await self.service.authenticate_device(
            device_id=data.device_id,
            credential=data.credential,
        )

        access_token = create_access_token(
            str(device.id),
            token_type="device",
            expires_delta=timedelta(minutes=30),
            extra_claims={"user_id": str(device.user_id)},
        )
        return DeviceAuthenticateResponse(
            access_token=access_token,
        )
