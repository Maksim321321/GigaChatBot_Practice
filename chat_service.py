async def generate(chat_id: int, text: str, mode:str) -> str:
        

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