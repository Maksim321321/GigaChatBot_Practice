from contextlib import asynccontextmanager

import httpx
from fastapi import FastAPI

from main import create_chat_service
from presentation import create_app


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with httpx.AsyncClient(timeout=30) as http_client:
        app.state.chat_service = create_chat_service(http_client)

        yield


app = create_app(lifespan=lifespan)
