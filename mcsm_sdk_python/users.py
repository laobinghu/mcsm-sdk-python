from httpx import AsyncClient
from urllib.parse import urljoin

from .base import Base


class Users(Base):
    def __init__(self, client: AsyncClient, endpoint: str, apikey: str, **kwargs):
        super().__init__(client, endpoint, apikey, **kwargs)

    async def get_user_list(
        self, page: int, page_size: int, userName: str = "", role: int = 1
    ) -> dict:
        params = {
            "apikey": self.apikey,
            "page": page,
            "page_size": page_size,
            **({"userName": userName} if userName != "" else {}),
            **({"role": role} if role != None else {}),
        }

        final_url = urljoin(
            self.endpoint,
            f"/api/auth/search",
        )
        response = await self.client.get(final_url, params=params)
        response.raise_for_status()
        return response.json()

    async def create_user(
        self, username: str, password: str, permission: int = 1
    ) -> dict:
        params = {
            "apikey": self.apikey,
        }
        data = {
            "username": username,
            "password": password,
            "permission": permission,
        }
        final_url = urljoin(
            self.endpoint,
            f"/api/auth",
        )
        response = await self.client.post(final_url, params=params, data=data)
        response.raise_for_status()
        return response.json()

    async def update_user(self, data: dict) -> dict:
        params = {
            "apikey": self.apikey,
        }
        final_url = urljoin(
            self.endpoint,
            f"/api/auth",
        )
        response = await self.client.put(final_url, params=params, data=data)
        response.raise_for_status()
        return response.json()

    async def delete_user(self, user_uuid: list[str]) -> dict:
        params = {
            "apikey": self.apikey,
        }

        final_url = urljoin(
            self.endpoint,
            f"/api/auth",
        )
        response = await self.delete_with_body(final_url, params=params, data=user_uuid)
        response.raise_for_status()
        return response.json()
