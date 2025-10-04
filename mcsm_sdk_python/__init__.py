from httpx import AsyncClient

from .dashboard import Dashboard
from .users import Users
from .instance import Instance


__all__ = ["McsmSdk"]


class McsmSdk(Dashboard, Users, Instance):
    def __init__(self, client: AsyncClient, endpoint: str, apikey: str = ""):
        super().__init__(client, endpoint, apikey)
    
    pass
