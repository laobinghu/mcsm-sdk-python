from abc import ABC, abstractmethod
from httpx import AsyncClient, Request, Response
from urllib.parse import urljoin
import json


class Base(ABC):
    def __init__(self, client: AsyncClient, endpoint: str, apikey: str,** kwargs):
        self.client = client
        self.endpoint = endpoint
        self.apikey = apikey
        # 可以在这里处理其他通用参数
        self.extra_kwargs = kwargs

    def _get_headers(self) -> dict:
        """构建基础请求头，包含认证信息和内容类型"""
        headers = {
            "Content-Type": "application/json",
            "X-Requested-With": "XMLHttpRequest",
            "charset":"utf-8"
        }
        return headers

    def _get_full_url(self, path: str) -> str:
        """拼接基础地址和路径，生成完整URL"""
        return urljoin(self.endpoint, path)

    async def delete_with_body(self, 
                              url: str, 
                              params: dict,
                              data: list, ) -> Response:
        """
        发送带有body的DELETE请求
        
        参数:
            url: API路径(相对于endpoint)
            params: 请求参数
            payload: 要发送的请求体数据(列表???)
            
        返回:
            httpx.Response对象
        """
        # 准备请求数据
        full_url = self._get_full_url(url)
        headers = self._get_headers()
        
        # 构建请求对象
        request = Request(
            method="DELETE",
            url=full_url,
            content=data,
            headers=headers,
            params=params
        )
        
        # 发送请求
        response = await self.client.send(request)
        response.raise_for_status()  # 自动处理HTTP错误状态码
        return response
