import os
from contextlib import asynccontextmanager

from app.agent.agent import Agent
from app.api.router import router as api_router
from app.controllers.chat_controller import ChatController
from app.core.exceptions import AppError
from app.db.session import create_db_engine, create_session_factory
from app.devices.client import DeviceClient
from app.devices.manager import DeviceManager
from app.handlers.exception_handler import (
    app_error_handler,
    unexpected_error_handler,
)
from app.providers.gemini.provider import GeminiProvider
from app.providers.groq.provider import GroqProvider
from app.providers.manager import ProviderManager
from app.tools.executor import ToolExecutor
from dotenv import load_dotenv
from fastapi import FastAPI
from sqlalchemy import text

load_dotenv()


@asynccontextmanager
async def lifespan(app: FastAPI):
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError("Groq api key not found")
    database_url = os.getenv("DATABASE_URL")

    if not database_url:
        raise RuntimeError("Database URL not found")

    engine = create_db_engine(database_url)
    app.state.db_engine = engine

    app.state.db_session_factory = create_session_factory(engine)

    async with engine.connect() as connection:
        result = await connection.execute(text("select version()"))
        print(result.scalar())

    device_manager = DeviceManager()

    windows_client = DeviceClient(
        base_url="http://127.0.0.1:8001",
    )

    await device_manager.register(
        device_id="windows-laptop", name="my windows laptop", client=windows_client
    )

    tool_definitions = device_manager.get_tool_definitions()
    tool_executor = ToolExecutor(device_manager)

    agent = Agent(tool_executor, 10)

    provider = GroqProvider(
        api_key=api_key,
        model="openai/gpt-oss-20b",
        tool_definitions=tool_definitions,
    )

    provider_manager = ProviderManager(provider)
    app.state.chat_controller = ChatController(
        provider_manager,
        agent,
    )

    try:
        yield
    finally:
        await provider.close()
        await device_manager.close()
        await engine.dispose()


app = FastAPI(lifespan=lifespan)
app.include_router(api_router)

app.add_exception_handler(AppError, app_error_handler)
app.add_exception_handler(Exception, unexpected_error_handler)

if __name__ == "__main__":
    from pathlib import Path

    import uvicorn

    sandbox_path = Path(__file__).parent / "sandbox"

    uvicorn.run(
        "main:app",
        host="127.0.0.1",
        port=8000,
        reload=True,
    )
