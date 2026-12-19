import os

from dotenv import load_dotenv

load_dotenv()
GIGACHAT_AUTH = os.getenv("GIGACHAT_AUTH")
GIGACHAT_SCOPE = os.getenv("GIGACHAT_SCOPE")
GIGACHAT_TOKEN_URL = os.getenv("GIGACHAT_TOKEN_URL")
GIGACHAT_MODEL = os.getenv("GIGACHAT_MODEL", "GigaChat-2-Max")
GIGACHAT_API_URL = os.getenv("GIGACHAT_API_URL")
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")


MODES = {
    "short": {
        "temperature": 0.3,
        "max_tokens": 150,
        "system_prompt": "Отвечай кратко, по существу, без лишних деталей."
    },

    "long": {
        "temperature": 0.5,
        "max_tokens": 1500,
        "system_prompt": "Отвечай подробно, объясняй причины, приводи примеры."
    },

    "creative": {
        "temperature": 1.3,
        "max_tokens": 1000,
        "system_prompt": "Отвечай креативно, предлагай необычные идеи и решения."
    }
}