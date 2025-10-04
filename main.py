from mcsm_sdk_python import McsmSdk
from httpx import AsyncClient


def main():
    http_client = AsyncClient()
    mcsm = McsmSdk(http_client, "http://127.0.0.1:2333", "your_apikey")
    print("Hello from mcsm_sdk_python!", mcsm.get_overview())


if __name__ == "__main__":
    main()
