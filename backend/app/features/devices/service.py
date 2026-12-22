import uuid

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import InvalidDeviceCredentialsError

from app.db.models.device import Device
from app.features.devices.security import (
    generate_device_credential,
    hash_device_credential,
    verify_device_credential,
)


class DeviceService:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def register_device(
        self,
        user_id: uuid.UUID,
        name: str,
        platform: str,
    ) -> tuple[Device, str]:
        # generate device credential
        credential = generate_device_credential()

        device = Device(
            user_id=user_id,
            name=name,
            platform=platform,
            credential_hash=hash_device_credential(credential),
        )

        self.session.add(device)

        try:
            await self.session.commit()
            await self.session.refresh(device)
        except Exception:
            await self.session.rollback()
            raise

        return device, credential

    async def authenticate_device(
        self,
        device_id: uuid.UUID,
        credential: str,
    ) -> Device:
        result = await self.session.execute(
            select(Device).where(Device.id == device_id)
        )
        device = result.scalar_one_or_none()

        if device is None:
            # raised instead of device not found to conceal device existence during auth
            raise InvalidDeviceCredentialsError("Invalid device credentials.")

        if not verify_device_credential(credential, device.credential_hash):
            raise InvalidDeviceCredentialsError("Invalid device credentials.")

        return device

    async def get_registered_device(
        self,
        device_id: uuid.UUID,
        user_id: uuid.UUID,
    ) -> Device | None:
        result = await self.session.execute(
            select(Device).where(
                Device.id == device_id,
                Device.user_id == user_id,
            )
        )
        return result.scalar_one_or_none()
