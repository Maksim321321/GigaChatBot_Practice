from typing import Annotated

from fastapi import Depends, FastAPI

from application import ChatService

from .schemas import ChatRequest, ChatResponse, HistoryResponse, Message


def create_app(service: ChatService) -> FastAPI:
    app = FastAPI(title="GigaChatAPI")

    def get_chat_service() -> ChatService:
        return service

    @app.post("/chat", response_model=ChatResponse)
    async def chat(
        request: ChatRequest,
        service: Annotated[ChatService, Depends(get_chat_service)],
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
        service: Annotated[ChatService, Depends(get_chat_service)],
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
        service: Annotated[ChatService, Depends(get_chat_service)],
    ) -> None:
        service.clear_history(chat_id=chat_id)

    return app