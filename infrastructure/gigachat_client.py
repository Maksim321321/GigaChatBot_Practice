import asyncio
import uuid
from time import time

import httpx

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
        self._access_token: str | None = None
        self._expires_at: float = 0
        self._token_lock = asyncio.Lock()
        self._request_semaphore = asyncio.Semaphore(1)

    async def _request_token(self) -> dict:
        headers={
            'Content-Type': 'application/x-www-form-urlencoded',
            'Accept': 'application/json',
            'RqUID': str(uuid.uuid4()),
            'Authorization': f'Basic {self._auth_key}'
        }
        
        data = {"scope": self._scope}
        
        async with httpx.AsyncClient(verify=False,
                        timeout=30) as client:
        
            response = await client.post(
                url = self._token_url,
                headers=headers,
                data=data
            )
            response.raise_for_status()
        
            return response.json()


    async def _get_token(self) -> str:
        async with self._token_lock:

            if self._access_token is None or self._expires_at - time() < 60:
                        request_token = await self._request_token()

                        token = request_token["access_token"]

                        if not isinstance(token, str) or not token:
                            raise RuntimeError("Invalid access token")

                        self._access_token = token
                        self._expires_at = request_token["expires_at"] / 1000


            return self._access_token 


    async def generate_response(self, messages: list[dict[str,str]], mode: str) -> str:
        
        token = await self._get_token()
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
        async with self._request_semaphore, httpx.AsyncClient(verify=False,
                        timeout=30) as client:
            response = await client.post(
                url = self._api_url,
                headers=headers,
                json=payload,
            )
            if response.status_code == 429:
                print(response.text)
                print(response.headers.get("Retry-After"))

            response.raise_for_status()
            return response.json()["choices"][0]["message"]["content"]