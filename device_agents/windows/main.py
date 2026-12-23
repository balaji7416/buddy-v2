import asyncio
import os

import keyring
from app.agent import WindowsAgent
from app.auth import authenticate_device
from app.tools.registry import create_registry
from dotenv import load_dotenv

SERVICE_NAME = "buddy-v2"


async def main():
    load_dotenv()
    device_id = keyring.get_password(
        SERVICE_NAME,
        "active_device_id",
    )

    if device_id is None:
        raise RuntimeError("No registered Buddy device found.")

    credential = keyring.get_password(
        SERVICE_NAME,
        f"device:{device_id}",
    )

    http_backend_url = os.getenv(
        "BUDDY_BACKEND_HTTP_URL",
        "http://127.0.0.1:8000",
    )

    ws_backend_url = os.getenv(
        "BUDDY_BACKEND_WS_URL",
        "ws://127.0.0.1:8000/devices/connect",
    )

    device_token = await authenticate_device(
        backend_url=http_backend_url,
        device_id=device_id,
        device_credential=credential,
    )

    registry = create_registry()

    agent = WindowsAgent(
        backend_url=ws_backend_url,
        device_token=device_token,
        registry=registry,
    )

    await agent.connect()


if __name__ == "__main__":
    asyncio.run(main())
