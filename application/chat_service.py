from .interfaces import LLMClient, MessageRepository


class ChatService:

    def __init__(
        self,
        llm_client: LLMClient,
        repository: MessageRepository,
    ) -> None:
        self._llm_client = llm_client
        self._repository = repository

    def process_message(
        self, chat_id: int, text: str, mode: str
    ) -> str:
        self._repository.add_message(chat_id=chat_id, role="user", content=text)

        messages = self._repository.get_history(chat_id)
        print(f"Chat ID: {chat_id}")
        # # 
        # print(f"Количество сообщений: {len(messages)}")

        # for message in messages:
        #     print(message)
        # # 
        response = self._llm_client.generate_response(messages, mode)

        self._repository.add_message(chat_id=chat_id, content=response, role="assistant")

        return response

    def clear_history(self, chat_id: int) -> None:

        self._repository.clear_history(chat_id)

    def get_history(self, chat_id: int) -> list[dict[str,str]]:
        return self._repository.get_history(chat_id=chat_id)