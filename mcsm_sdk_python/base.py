from abc import ABC, abstractmethod
from httpx import AsyncClient
from urllib.parse import urljoin


class Base(ABC):
    def __init__(self, client: AsyncClient, endpoint: str, apikey: str, **kwargs):
        self.client = client
        self.endpoint = endpoint
        self.apikey = apikey
