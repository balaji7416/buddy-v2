import httpx


async def authenticate_device(
    backend_url: str,
    device_id: str,
    device_credential: str,
) -> str:

    async with httpx.AsyncClient(
        base_url=backend_url,
        timeout=10.0,
    ) as client:
        response = await client.post(
            "/devices/authenticate",
            json={
                "device_id": device_id,
                "credential": device_credential,
            },
        )

        response.raise_for_status()

        return response.json()["access_token"]
