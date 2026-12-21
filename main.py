import asyncio
import httpx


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


def create_chat_service(http_client: httpx.AsyncClient) -> ChatService:

    repository = MemoryMessageRepository()

    client = GigaChatClient(
        GIGACHAT_AUTH,
        GIGACHAT_SCOPE,
        GIGACHAT_TOKEN_URL,
        GIGACHAT_API_URL,
        GIGACHAT_MODEL,
        http_client=http_client
    )

    return ChatService(
        llm_client=client,
        repository=repository
    )


async def main():
    if not TELEGRAM_TOKEN:
        raise RuntimeError("TELEGRAM_TOKEN is not configured")

    async with httpx.AsyncClient(timeout=30) as http_client:
        service = create_chat_service(http_client)

        bot = create_bot(TELEGRAM_TOKEN, service)

        await bot.infinity_polling()

if __name__ == "__main__":
    asyncio.run(main())