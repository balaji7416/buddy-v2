import os
from contextlib import asynccontextmanager

from dotenv import load_dotenv
from fastapi import FastAPI

from app.agent.agent import Agent
from app.api.router import router as api_router
from app.controllers.chat_controller import ChatController
from app.providers.gemini.provider import GeminiProvider
from app.providers.manager import ProviderManager

load_dotenv()


@asynccontextmanager
async def lifespan(app: FastAPI):
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("Gemini api key not found")
    provider = GeminiProvider(api_key, "gemini-3.5-flash-lite")
    provider_manager = ProviderManager(provider)
    agent = Agent()

    app.state.chat_controller = ChatController(provider_manager, agent)

    yield


app = FastAPI(lifespan=lifespan)
app.include_router(api_router)
