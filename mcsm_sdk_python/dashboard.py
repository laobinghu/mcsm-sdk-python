from httpx import AsyncClient
from urllib.parse import urljoin


class Dashboard:
    def __init__(self, client: AsyncClient, endpoint: str, **kwargs):
        self.client = client
        self.endpoint = endpoint

    async def get_overview(self):
        final_url = urljoin(self.endpoint, "/api/overview")
        response = await self.client.get(final_url)
        response.raise_for_status()
        return response.json()
