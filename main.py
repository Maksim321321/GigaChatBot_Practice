from application import ChatService
from config import (
    GIGACHAT_API_URL,
    GIGACHAT_AUTH,
    GIGACHAT_MODEL,
    GIGACHAT_SCOPE,
    GIGACHAT_TOKEN_URL,
)
from infrastructure import GigaChatClient, MemoryMessageRepository


def create_chat_service() -> ChatService:

    repository = MemoryMessageRepository

    client = GigaChatClient(
        GIGACHAT_AUTH,
        GIGACHAT_SCOPE,
        GIGACHAT_TOKEN_URL,
        GIGACHAT_API_URL,
        GIGACHAT_MODEL
    )

    return ChatService(
        llm_client=client,
        repository=repository
    )