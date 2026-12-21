from typing import Annotated

from fastapi import Depends, FastAPI, Request
from starlette.types import Lifespan

from application import ChatService

from .schemas import ChatRequest, ChatResponse, HistoryResponse, Message


def get_chat_service(request: Request) -> ChatService:
    return request.app.state.chat_service
    
ServiceDep = Annotated[ChatService, Depends(get_chat_service)]

def create_app(lifespan: Lifespan[FastAPI]) -> FastAPI:
    app = FastAPI(
        title="GigaChatAPI",
        lifespan=lifespan 
        )

    @app.post("/chat", response_model=ChatResponse)
    async def chat(
        request: ChatRequest,
        service: ServiceDep,
    ) -> ChatResponse:
        response = await service.process_message(
            request.chat_id,
            request.message,
            request.mode,
        )
        return ChatResponse(response=response)

    @app.get("/history/{chat_id}", response_model=HistoryResponse)
    async def get_history(
        chat_id: int,
        service: ServiceDep,
    ) -> HistoryResponse:
        messages = service.get_history(chat_id)

        return HistoryResponse(
            chat_id=chat_id,
            messages=[
                Message.model_validate(message)
                for message in messages
            ],
        )

    @app.delete("/history/{chat_id}", status_code=204)
    async def clear_history(
        chat_id: int,
        service: ServiceDep,
    ) -> None:
        service.clear_history(chat_id=chat_id)

    return app