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

from fastapi import WebSocket, WebSocketDisconnect
from app.features.devices.security import decode_device_token
from app.devices.client import DeviceClient
from app.devices.manager import ConnectedDevice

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


@router.websocket("/connect")
async def connect_device(websocket: WebSocket):
    # 1.validate bearer token
    authorization = websocket.headers.get("authorization", "")
    scheme, _, token = authorization.partition(" ")

    if scheme.lower() != "bearer" or not token:
        await websocket.close(code=1008)
        return

    try:
        device_id, user_id = decode_device_token(token)
    except Exception:
        await websocket.close(code=1008)
        return

    # 2. verify that the device exists and belong to the user
    session_factory = websocket.app.state.db_session_factory

    async with session_factory() as session:
        device = await DeviceService(session).get_registered_device(
            device_id=device_id,
            user_id=user_id,
        )

        if device is None:
            await websocket.close(1008)
            return

        device_name = device.name

    # 3. accept the connection
    await websocket.accept()

    client = DeviceClient(websocket)
    device_manager = websocket.app.state.device_manager
    registered = False

    try:
        capabilities = await client.start()

        connected_device = ConnectedDevice(
            device_id=str(device_id),
            user_id=str(user_id),
            name=device_name,
            client=client,
            capabilities=capabilities,
        )

        device_manager.register(connected_device)
        registered = True

        await client.wait_closed()

    except WebSocketDisconnect:
        pass

    except ValueError:
        await websocket.close(code=1008)

    finally:
        if registered:
            device_manager.unregister(str(device_id), client)

        await client.close()
