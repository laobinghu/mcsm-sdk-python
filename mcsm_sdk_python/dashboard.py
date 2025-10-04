from httpx import AsyncClient
from urllib.parse import urljoin

from .base import Base


class Dashboard(Base):
    def __init__(self, client: AsyncClient, endpoint: str, apikey: str, **kwargs):
        super().__init__(client, endpoint, apikey, **kwargs)

    async def get_overview(self) -> dict:
        final_url = urljoin(self.endpoint, f"/api/overview?apikey={self.apikey}")
        response = await self.client.get(final_url)
        response.raise_for_status()
        return response.json()
