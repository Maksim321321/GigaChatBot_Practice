from typing import Literal

from pydantic import BaseModel


class ChatRequest(BaseModel):
    chat_id: int
    message: str
    mode: Literal["short", "long", "creative"] = "short"


class ChatResponse(BaseModel):
    response: str


class Message(BaseModel):
    role: Literal["user", "assistant"]
    content: str


class HistoryResponse(BaseModel):
    chat_id: int
    messages: list[Message]
