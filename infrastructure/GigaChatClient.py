import uuid

import requests

from application import LLMClient
from config import MODES


class GigaChatClient(LLMClient):

    def __init__(
        self,
        auth_key: str,
        scope: str,
        token_url: str,
        api_url: str,
        model: str,
    ) -> None:
        self._auth_key = auth_key
        self._scope = scope
        self._token_url = token_url
        self._api_url = api_url
        self._model = model


    def _get_token(self) -> str:
        headers={
            'Content-Type': 'application/x-www-form-urlencoded',
            'Accept': 'application/json',
            'RqUID': str(uuid.uuid4()),
            'Authorization': f'Basic {self._auth_key}'
        }
        
        data = f"scope={self._scope}"
        
        response = requests.post(
            url = self._token_url,
            headers=headers,
            data=data,
            verify=False,
            timeout=30
        )
        response.raise_for_status()
        return response.json()["access_token"]

    def generate_response(self, messages: list[dict[str,str]], mode: str) -> str:
        
        token = self._get_token()
        config = MODES[mode]
        headers = {
            'Content-Type': 'application/json',
            'Accept': 'application/json',
            'Authorization': f'Bearer {token}'
        }
        
        payload = {
            "model": self._model,
        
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
            url = self._api_url,
            headers=headers,
            json=payload,
            verify=False,
            timeout=30
        )
        response.raise_for_status()
        return response.json()["choices"][0]["message"]["content"]