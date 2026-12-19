import os
import uuid

import requests
from dotenv import load_dotenv

from config import MODES

load_dotenv()
GIGACHAT_AUTH = os.getenv("GIGACHAT_AUTH")
GIGACHAT_SCOPE = os.getenv("GIGACHAT_SCOPE")
GIGACHAT_TOKEN_URL = os.getenv("GIGACHAT_TOKEN_URL")
GIGACHAT_MODEL = os.getenv("GIGACHAT_MODEL", "GigaChat-2-Max")
GIGACHAT_API_URL = os.getenv("GIGACHAT_API_URL")
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")

if not GIGACHAT_AUTH:
    raise ValueError("GIGACHAT_AUTH is not set")

def get_token():
    headers={
        'Content-Type': 'application/x-www-form-urlencoded',
        'Accept': 'application/json',
        'RqUID': str(uuid.uuid4()),
        'Authorization': f'Basic {GIGACHAT_AUTH}'
    }

    data = f"scope={GIGACHAT_SCOPE}"

    response = requests.post(
        url = GIGACHAT_TOKEN_URL,
        headers=headers,
        data=data,
        verify=False
    )
    return response

def generatre_response(messages: list, mode: str = "short"):

    token = get_token().json()["access_token"]

    config = MODES[mode]

    headers = {
        'Content-Type': 'application/json',
        'Accept': 'application/json',
        'Authorization': f'Bearer {token}'
    }

    payload = {
        "model": GIGACHAT_MODEL,

        "messages": [
            {
                "role": "system",
                "content": config["system_prompt"]
            },
            *messages
        ],
        "temperature": config["temperature"],
        "max_tokens": config["max_tokens"],
        "stream": False
    }
    response = requests.post(
        url = GIGACHAT_API_URL,
        headers=headers,
        json=payload,
        verify=False
    )
    return response.json()["choices"][0]["message"]["content"]

def main():

    generatre_response([{"role": "user", "content": "Привет, кто такой MJ?"}])


if __name__ == "__main__":
    main()