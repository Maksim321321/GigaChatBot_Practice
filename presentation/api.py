from fastapi import FastAPI

from application import ChatService

from .schemas import ChatRequest, ChatResponse, HistoryResponse


def create_app(service: ChatService) -> FastAPI:

    app = FastAPI(title="GigaChatAPI")

    @app.post("/chat", response_model=ChatResponse)
    async def chat(request: ChatRequest) -> ChatResponse:
        response = await service.process_message(request.chat_id, request.message, request.mode)
        return ChatResponse(response=response)

    @app.get("/history/{chat_id}", response_model=HistoryResponse)
    async def get_history(chat_id: int) -> HistoryResponse:
        messages = service.get_history(chat_id=chat_id)

        return HistoryResponse(
            chat_id=chat_id,
            messages=messages,
        )

    @app.delete("/history/{chat_id}", status_code=204)
    async def clear_history(chat_id: int) -> None:
        service.clear_history(chat_id=chat_id)

    return app