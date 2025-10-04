from httpx import AsyncClient
from urllib.parse import urljoin

from .base import Base


class Instance(Base):
    def __init__(self, client: AsyncClient, endpoint: str, apikey: str, **kwargs):
        super().__init__(client, endpoint, apikey, **kwargs)

    async def get_instances_list(
        self,
        daemonId: str,
        page: int,
        page_size: int,
        status: str,
        instance_name: str = "",
    ) -> dict:
        params = {
            "apikey": self.apikey,
            "page": page,
            "page_size": page_size,
            "daemonId": daemonId,
            "status": status,
            **({"instance_name": instance_name} if instance_name != "" else {}),
        }

        final_url = urljoin(
            self.endpoint,
            f"/api/service/remote_service_instances",
        )
        response = await self.client.get(final_url, params=params)
        response.raise_for_status()
        return response.json()

    async def get_instances_info(
        self,
        daemonId: str,
        page: int,
        page_size: int,
        status: str,
        instance_id: str = "",
    ) -> dict:
        params = {
            "apikey": self.apikey,
            "daemonId": daemonId,
            "uuid": instance_id,
        }

        final_url = urljoin(
            self.endpoint,
            f"/api/instance",
        )
        response = await self.client.get(final_url, params=params)
        response.raise_for_status()
        return response.json()

    async def create_instance(self, daemonId: str, data: dict) -> dict:
        params = {"apikey": self.apikey, "daemonId": daemonId}
        final_url = urljoin(
            self.endpoint,
            f"/api/instance",
        )
        response = await self.client.post(final_url, params=params, data=data)
        response.raise_for_status()
        return response.json()

    async def update_instance_config(self, daemonId: str, data: dict) -> dict:
        params = {"apikey": self.apikey, "daemonId": daemonId}
        final_url = urljoin(
            self.endpoint,
            f"/api/instance",
        )
        response = await self.client.post(final_url, params=params, data=data)
        response.raise_for_status()
        return response.json()

    async def delete_user(
        self, daemonId: str, uuids: list[str], deleteFile: bool = False
    ) -> dict:
        data = {"uuids": uuids, "deleteFile": deleteFile}
        params = {"apikey": self.apikey, "daemonId": daemonId}
        final_url = urljoin(
            self.endpoint,
            f"/api/auth",
        )
        response = await self.delete_with_body(final_url, params=params, data=data)
        response.raise_for_status()
        return response.json()

    async def instances_operate(
        self,
        method: str,
        isBatch: bool = False,
        daemonId: str = "",
        instance_id: str = "",
        instance_list: dict[str, str] = {},
    ) -> dict:
        """执行实例操作,支持单个实例和批量实例操作

        Args:
            method (str): 操作方法名称,如 'start', 'stop', 'restart', 'kill'
            isBatch (bool, optional): 是否为批量操作. 默认为 False
            daemonId (str, optional): 守护进程ID. 默认为空字符串
            instance_id (str, optional): 实例ID,单个操作时使用. 默认为空字符串
            instance_list (dict[str, str], optional): 实例列表,批量操作时使用. 默认为空字典,示例：
                [
                    {
                        "daemonId": "daemon-123",
                        "instanceUuids": ["uuid-1", "uuid-2", "uuid-3"]
                    },
                    {
                        "daemonId": "daemon-456",
                        "instanceUuids": ["uuid-4", "uuid-5"]
                    }
                ]

        Returns: dict: API响应结果,包含操作状态和相关信息

        Raises: httpx.HTTPStatusError: 当HTTP请求返回错误状态码时抛出
        """
        params = {
            "apikey": self.apikey,
            "daemonId": daemonId,
            **({"uuid": instance_id} if not isBatch else {}),
            **({"daemonId": daemonId} if not isBatch else {}),
        }
        data = [instance_list] if isBatch else []
        final_url = urljoin(
            self.endpoint,
            f"/api/protected_instance/{method}"
            if not isBatch
            else f"/api/instance/multi_{method}",
        )
        response = await self.client.get(final_url, params=params)
        response.raise_for_status()
        return response.json()

    async def update_instance(self, daemonId: str, uuid: str) -> dict:
        params = {
            "apikey": self.apikey,
            "daemonId": daemonId,
            "uuid": uuid,
            "task_name": "update",
        }
        final_url = urljoin(
            self.endpoint,
            f"/api/protected_instance/asynchronous",
        )
        response = await self.client.post(final_url, params=params)
        response.raise_for_status()
        return response.json()

    async def send_command(
        self,
        daemonId: str,
        instance_id: str,
        command: str,
    ) -> dict:
        params = {
            "apikey": self.apikey,
            "daemonId": daemonId,
            "uuid": instance_id,
            "command": command,
        }

        final_url = urljoin(
            self.endpoint,
            f"/api/protected_instance/command",
        )
        response = await self.client.get(final_url, params=params)
        response.raise_for_status()
        return response.json()

    async def get_instance_log(
        self,
        daemonId: str,
        instance_id: str,
        size: int = 1,
    ) -> dict:
        params = {
            "apikey": self.apikey,
            "daemonId": daemonId,
            "uuid": instance_id,
            **({"size": size} if size != None else {}),
        }

        final_url = urljoin(
            self.endpoint,
            f"/api/protected_instance/outputlog",
        )
        response = await self.client.get(final_url, params=params)
        response.raise_for_status()
        return response.json()

    async def install_instance(
        self,
        daemonId: str,
        instance_id: str,
        targetUrl: str,
        title: str,
        description: str,
    ) -> dict:
        params = {
            "apikey": self.apikey,
            "daemonId": daemonId,
            "uuid": instance_id,
        }
        data = {
            "targetUrl": targetUrl,
            "title": title,
            "description": description,
        }
        final_url = urljoin(
            self.endpoint,
            f"/api/protected_instance/install_instance",
        )
        response = await self.client.post(final_url, params=params, data=data)
        response.raise_for_status()
        return response.json()
