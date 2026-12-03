import asyncio
import os

import httpx

BASE_URL = "http://127.0.0.1:8000"


async def send_message(message: str) -> str:
    async with httpx.AsyncClient(base_url=BASE_URL) as client:
        response = await client.post(
            "/chat",
            json={"text": message},
        )
        response.raise_for_status()
        return response.json()["text"]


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
            print(f"\n[Error] {exc}\n")


if __name__ == "__main__":
    asyncio.run(main())
