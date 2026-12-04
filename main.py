import os
from contextlib import asynccontextmanager

from dotenv import load_dotenv
from fastapi import FastAPI

from app.agent.agent import Agent
from app.api.router import router as api_router
from app.controllers.chat_controller import ChatController
from app.core.exceptions import AppError
from app.handlers.exception_handler import (
    app_error_handler,
    unexpected_error_handler,
)
from app.providers.gemini.provider import GeminiProvider
from app.providers.groq.provider import GroqProvider
from app.providers.manager import ProviderManager
from app.tools.executor import ToolExecutor
from app.tools.registry import registry

load_dotenv()


@asynccontextmanager
async def lifespan(app: FastAPI):
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError("Groq api key not found")

    tool_definitions = registry.get_all_definitions()
    tool_executor = ToolExecutor(registry)
    agent = Agent(tool_executor, 10)

    provider = GroqProvider(
        api_key=api_key,
        model="openai/gpt-oss-20b",
        tool_definitions=tool_definitions,
    )
    provider_manager = ProviderManager(provider)
    app.state.chat_controller = ChatController(provider_manager, agent)

    yield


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
        reload_excludes=[str(sandbox_path)],
    )
