import asyncio
import os

from app.agent import WindowsAgent
from app.tools.registry import create_registry
from dotenv import load_dotenv


async def main():
    load_dotenv()

    backend_url = os.getenv(
        "BUDDY_BACKEND_URL",
        "ws://127.0.0.1:8000/devices/connect",
    )

    device_token = os.environ["BUDDY_DEVICE_TOKEN"]

    registry = create_registry()

    agent = WindowsAgent(
        backend_url=backend_url,
        device_token=device_token,
        registry=registry,
    )

    await agent.connect()


if __name__ == "__main__":
    asyncio.run(main())
