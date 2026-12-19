import asyncio

from application import ChatService
from config import (
    GIGACHAT_API_URL,
    GIGACHAT_AUTH,
    GIGACHAT_MODEL,
    GIGACHAT_SCOPE,
    GIGACHAT_TOKEN_URL,
    TELEGRAM_TOKEN,
)
from infrastructure import GigaChatClient, MemoryMessageRepository
from presentation import create_bot


def create_chat_service() -> ChatService:

    repository = MemoryMessageRepository()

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


async def main():
    service = create_chat_service()
    bot = create_bot(TELEGRAM_TOKEN, service)

    await bot.polling(non_stop=True, request_timeout=90)

if __name__ == "__main__":
    asyncio.run(main())