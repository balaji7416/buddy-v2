from pydantic import BaseModel, Field
import uuid


class DeviceRegisterRequest(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    platform: str = Field(min_length=1, max_length=50)


class DeviceRegisterResponse(BaseModel):
    id: uuid.UUID
    name: str
    platform: str
    credential: str


class DeviceAuthenticateRequest(BaseModel):
    device_id: uuid.UUID
    credential: str


class DeviceAuthenticateResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
