import asyncio

import httpx

from application import ChatService
from config import (
    GIGACHAT_API_URL,
    GIGACHAT_AUTH,
    GIGACHAT_MODEL,
    GIGACHAT_SCOPE,
    GIGACHAT_TOKEN_URL,
)
from infrastructure import GigaChatClient, MemoryMessageRepository



async def main() -> None:
    async with httpx.AsyncClient(timeout=30, verify=False) as http_client:
        client = GigaChatClient(
            auth_key=GIGACHAT_AUTH,
            scope=GIGACHAT_SCOPE,
            token_url=GIGACHAT_TOKEN_URL,
            api_url=GIGACHAT_API_URL,
            model=GIGACHAT_MODEL,
            http_client=http_client
        )

        response = await client.generate_response(
            [{"role": "user", "content": "Что такое RAG?"}],
            mode="short",
        )

        print(response)

        repository = MemoryMessageRepository()
        service = ChatService(client, repository)

        print(await service.process_message(123, "Меня зовут Максим", "short"))
        print(await service.process_message(123, "Как меня зовут?", "short"))

        print(repository.get_history(123))

        service.clear_history(123)

        assert repository.get_history(123) == []

        print("Тест успешно пройден")


if __name__ == "__main__":
    asyncio.run(main())
