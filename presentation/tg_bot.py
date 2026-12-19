import asyncio

from telebot.async_telebot import AsyncTeleBot

from application import ChatService


def create_bot(
        token:str,
        service: ChatService
) -> AsyncTeleBot:
    bot = AsyncTeleBot(token)
    user_mode: dict[int,str] = {}

    @bot.message_handler(commands = ["start"])
    async def send_welcome(message):
        await bot.send_message(message.chat.id, "Привет! Я асинхронный бот")

    @bot.message_handler(commands=["short", "long", "creative"])
    async def change_mode(message):

        chat_id = message.chat.id
        mode = message.text[1:]
        user_mode[chat_id] = mode

        await bot.send_message(
            chat_id, 
            text=f"Установлен режим {mode}"
        )

    @bot.message_handler(commands=["clear"])
    async def clear_history(message):
        chat_id = message.chat.id 

        service.clear_history(chat_id)
        await bot.send_message(
            chat_id,
            "История диалога очищена"
        )


    @bot.message_handler(content_types=["text"])
    async def generate(message):
        chat_id = message.chat.id
        text = message.text
        mode = user_mode.get(chat_id, "short")

        response = await asyncio.to_thread(
            service.process_message,
            chat_id, 
            text, 
            mode
        )

        await bot.send_message(
            message.chat.id,
            text=response
        )



    return bot 
