import asyncio 
import get_token

from telebot.async_telebot import AsyncTeleBot
from get_token import TELEGRAM_TOKEN


if not TELEGRAM_TOKEN:
    raise ValueError("TELEGRAM_TOKEN is not set")

bot = AsyncTeleBot(TELEGRAM_TOKEN)

@bot.message_handler(commands = ["start"])
async def send_welcome(message):
    await bot.send_message(message.chat.id, "Привет! Я асинхронный бот")

user_mode = {}

@bot.message_handler(commands=["short", "long", "creative"])
async def change_mode(message):

    chat_id = message.chat.id
    mode = message.text[1:]
    user_mode[chat_id] = mode

    await bot.send_message(
         chat_id, 
         text=f"Установлен режим {mode}"
    )

    print(message,"\r\n", mode, chat_id)
     



history = {}

@bot.message_handler(content_types=["text"])
async def generate(message):
        
        user_text = message.text
        chat_id = message.chat.id

        messages = history.setdefault(chat_id,[])
        messages = history[chat_id]

        mode = user_mode.get(chat_id, "short")

        messages.append({
            "role": "user",
            "content": user_text 
        }) 

        
        answer = get_token.generatre_response(
            messages=messages,
            mode=mode
        )

        messages.append({
            "role": "assistant",
            "context": answer
        }
        )

        await bot.send_message(
            message.chat.id,
            text=answer,
            parse_mode="HTML"
        )

        print(history)


def main():
    asyncio.run(bot.polling(non_stop=True, request_timeout=90))
    change_mode()

if __name__ == "__main__":
    main()
