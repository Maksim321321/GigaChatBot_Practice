from abc import ABC, abstractmethod


class MessageRepository(ABC):
    
    @abstractmethod
    def get_history(self, chat_id: int) -> list[dict[str,str]]:
        pass

    @abstractmethod
    def add_message(self, chat_id: int, role: str, content: str) -> None:
        pass

    @abstractmethod
    def clear_history(self, chat_id: int) -> None:
        pass


class LLMClient(ABC):

    @abstractmethod
    async def generate_response(
        self, messages: list[dict[str,str]], mode: str
    ) -> str:
        pass

