from httpx import AsyncClient

from .dashboard import Dashboard

__all__ = ["Dashboard"]


class McsmSdkPython(Dashboard):
    def __init__(self, client: AsyncClient, endpoint: str, apikey: str = ""):
        super().__init__(client, endpoint, apikey=apikey)
