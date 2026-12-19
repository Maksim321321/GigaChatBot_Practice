from application import MessageRepository


class MemoryMessageRepository(MessageRepository):

    def __init__(self):
        self._history: dict[int, list[dict[str,str]]] = {}
    
    def get_history(self, chat_id: int) -> list[dict[str,str]]:
        return [
            message.copy() 
            for message in self._history.get(chat_id, [])
        ]

    def add_message(self, chat_id: int, role: str, content: str) -> None:
        
        self._history.setdefault(chat_id, []).append(
            {"role": role, "content": content})

   
    def clear_history(self, chat_id: int) -> None:
        self._history.pop(chat_id, None)