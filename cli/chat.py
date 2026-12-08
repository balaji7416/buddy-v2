import asyncio
import os
import traceback

import httpx

BASE_URL = "http://127.0.0.1:8000"


async def send_message(message: str) -> str:
    async with httpx.AsyncClient(
        base_url=BASE_URL, timeout=httpx.Timeout(30.0)
    ) as client:
        response = await client.post(
            "/chat",
            json={"text": message},
        )
        print(f"[DEBUG] HTTP status: {response.status_code}")
        print(f"[DEBUG] Response body: {response.text!r}")

        response.raise_for_status()

        data = response.json()

        print(f"[DEBUG] Response type: {type(data)}")
        print(
            f"[DEBUG] Response keys: {list(data.keys()) if isinstance(data, dict) else 'Not a dict'}"
        )

        return data["text"]


async def main():
    while True:
        message = input("You: ").strip()

        if not message:
            continue

        if message == "/exit":
            print("Goodbye!")
            break

        if message == "/clear":
            os.system("cls" if os.name == "nt" else "clear")
            continue

        try:
            result = await send_message(message)
            print(f"\nBuddy: {result}\n")

        except Exception as exc:
            print(f"\n[Error] {type(exc).__name__}: {exc}")
            traceback.print_exc()


if __name__ == "__main__":
    asyncio.run(main())
