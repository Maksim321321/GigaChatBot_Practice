import asyncio
from time import perf_counter

from application import ChatService, LLMClient
from infrastructure.message_repository import MemoryMessageRepository


class FakeLLMClient(LLMClient):
    def __init__(self):
        self._semaphore = asyncio.Semaphore(2)

    async def generate_response(self, messages: list[dict[str, str]], mode: str) -> str:
        async with self._semaphore:
            await asyncio.sleep(2)

        return f"Ответ на: {messages}"


async def main() -> None:

    # service = create_chat_service()
    repository = MemoryMessageRepository()
    client = FakeLLMClient()
    service = ChatService(llm_client=client, repository=repository)

    start = perf_counter()

    for i in range(3):
        await service.process_message(i, f"Привет, это {i}-e сообщение", "short")

    seq_time = perf_counter() - start

    start = perf_counter()

    await asyncio.gather(
        *(
            service.process_message(
                i + 10, f"Асинхронная отправка сообщение {i}", "short"
            )
            for i in range(3)
        )
    )

    async_time = perf_counter() - start

    print(seq_time)
    print(async_time)
    print(service.get_history(11))


if __name__ == "__main__":
    asyncio.run(main())
