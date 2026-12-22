import asyncio

from fastapi import WebSocket, WebSocketDisconnect

from buddy_contracts.tools import ToolCall, ToolDefinition, ToolResult


class DeviceClient:
    def __init__(self, websocket: WebSocket):
        self._websocket = websocket
        self._pending: dict[str, asyncio.Future[ToolResult]] = {}
        self._capabilities: list[ToolDefinition] = []
        self._receive_task: asyncio.Task | None = None
        self._send_lock = asyncio.Lock()
        self._closed = False
        self._closed_event = asyncio.Event()

    async def start(self) -> list[ToolDefinition]:
        # receive initial capabilities from the agent.
        message = await self._websocket.receive_json()

        if message.get("type") != "capabilities":
            raise ValueError("Expected capabilities message.")

        self._capabilities = [
            ToolDefinition.model_validate(tool) for tool in message.get("tools", [])
        ]

        # start the single background receiver
        self._receive_task = asyncio.create_task(self._receive_loop())

        return self._capabilities

    async def execute(self, call: ToolCall) -> ToolResult:
        if self._closed:
            raise ConnectionError("Device is disconnected.")

        if call.id in self._pending:
            raise ValueError(f"Duplicate tool call ID: {call.id}")

        future = asyncio.get_running_loop().create_future()
        self._pending[call.id] = future

        try:
            async with self._send_lock:
                if self._closed:
                    raise ConnectionError("Device is disconnected.")

                await self._websocket.send_json(
                    {
                        "type": "execute",
                        "call": call.model_dump(mode="json"),
                    }
                )

            return await future

        finally:
            self._pending.pop(call.id, None)

    async def _receive_loop(self) -> None:
        try:
            while True:
                message = await self._websocket.receive_json()

                if message.get("type") != "tool_result":
                    continue

                result = ToolResult.model_validate(message["result"])
                future = self._pending.get(result.call_id)

                if future is not None and not future.done():
                    future.set_result(result)

        except WebSocketDisconnect:
            pass

        except asyncio.CancelledError:
            raise

        except Exception as exc:
            self._fail_pending(exc)

        finally:
            self._closed = True
            self._fail_pending(ConnectionError("Device connection closed."))
            self._closed_event.set()

    def _fail_pending(self, exc: Exception) -> None:
        for future in self._pending.values():
            if not future.done():
                future.set_exception(exc)

    async def close(self) -> None:
        if self._closed:
            return

        self._closed = True
        self._closed_event.set()

        self._fail_pending(ConnectionError("Device connection closed."))

        if self._receive_task is not None:
            self._receive_task.cancel()

            try:
                await self._receive_task
            except asyncio.CancelledError:
                pass

        try:
            await self._websocket.close()
        except (RuntimeError, WebSocketDisconnect):
            pass

    async def wait_closed(self) -> None:
        await self._closed_event.wait()

    def get_capabilities(self) -> list[ToolDefinition]:
        return self._capabilities
