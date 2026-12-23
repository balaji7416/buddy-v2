import httpx

from buddy_cli.config import BACKEND_URL
from buddy_cli.storage import get_user_token


class BuddyClient:
    def __init__(self, timeout: float = 10.0):
        self.client = httpx.Client(
            base_url=BACKEND_URL,
            timeout=timeout,
        )

    def post(self, endpoint: str, data: dict, authenticated=False):
        headers = {}

        if authenticated:
            token = get_user_token()
            if token is None:
                raise RuntimeError("Please log in first.")

            headers["Authorization"] = f"Bearer {token}"

        return self.client.post(
            endpoint,
            json=data,
            headers=headers,
        )

    def close(self):
        self.client.close()
