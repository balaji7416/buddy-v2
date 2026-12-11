from contextlib import asynccontextmanager

import uvicorn
from app.api.routes import router
from app.tools.registry import create_registry
from fastapi import FastAPI


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.registry = create_registry()
    yield


app = FastAPI(lifespan=lifespan)

app.include_router(router)


if __name__ == "__main__":
    uvicorn.run(
        app,
        host="127.0.0.1",
        port=8001,
    )
