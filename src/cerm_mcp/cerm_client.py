import time
import httpx

from . import config


class CermClient:
    def __init__(self):
        self.http = httpx.AsyncClient(
            base_url=config.CERM_TOKEN_URL,
            timeout=30,
        )

        self.access_token = None
        self.access_token_expires_at = 0

    async def authenticate(self):
        response = await self.http.post(
            config.CERM_TOKEN_URL,
            data={
                "grant_type": "password",
                "client_id": config.CERM_CLIENT_ID,
                "client_secret": config.CERM_CLIENT_SECRET,
                "username": config.CERM_USERNAME,
                "password": config.CERM_PASSWORD,
            },
        )
        response.raise_for_status()
        token_data = response.json()
        self.access_token = token_data["access_token"]
        self.access_token_expires_at = time.monotonic() + token_data["expires_in"]

    async def _request(self, method: str, endpoint: str, accept: str = "application/json", **kwargs):
        if (
            not self.access_token
            or time.monotonic() >= self.access_token_expires_at
        ):
            await self.authenticate()

        response = await self.http.request(
            method,
            endpoint,
            headers={
                "Authorization": f"Bearer {self.access_token}",
                "Accept": accept
            },
            **kwargs,
        )

        if response.status_code == 401:
            await self.authenticate()
            response = await self.http.request(
                method,
                endpoint,
                headers={
                    "Authorization": f"Bearer {self.access_token}",
                    "Accept": accept
                },
                **kwargs,
            )

        response.raise_for_status()
        return response

    async def request(self, method: str, endpoint: str, **kwargs):
        response = await self._request(method, endpoint, **kwargs)
        return response.json()

    async def request_bytes(self, method: str, endpoint: str, accept: str = "application/pdf", **kwargs):
        response = await self._request(method, endpoint, accept=accept, **kwargs)
        return response.content

    async def close(self):
        await self.http.aclose()