import os

from dotenv import load_dotenv

load_dotenv()


def get_required_env(name: str) -> str:
    value = os.getenv(name)

    if not value:
        raise RuntimeError(
            f"Environment variable {name} is not configured"
        )

    return value

GIGACHAT_AUTH = get_required_env("GIGACHAT_AUTH")
GIGACHAT_SCOPE = get_required_env("GIGACHAT_SCOPE")
GIGACHAT_TOKEN_URL = get_required_env("GIGACHAT_TOKEN_URL")
GIGACHAT_API_URL = get_required_env("GIGACHAT_API_URL")
GIGACHAT_MODEL = get_required_env("GIGACHAT_MODEL")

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