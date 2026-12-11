from dataclasses import dataclass

from app.devices.client import DeviceClient
from buddy_contracts.tools import ToolDefinition


@dataclass
class ManagedDevice:
    device_id: str
    name: str
    client: DeviceClient
    capabilities: list[ToolDefinition]


class DeviceManager:
    def __init__(self):
        self._devices: dict[str, ManagedDevice] = {}

    async def register(
        self,
        device_id: str,
        name: str,
        client: DeviceClient,
    ) -> None:
        if device_id in self._devices:
            raise ValueError(f"Device already registered: {device_id}")

        capabilities = await client.get_capabilities()

        device = ManagedDevice(
            device_id=device_id,
            name=name,
            client=client,
            capabilities=capabilities,
        )

        self._devices[device_id] = device

    def get_device(self, device_id: str) -> ManagedDevice | None:
        return self._devices.get(device_id)

    def get_tool_provider(
        self, tool_name: str
    ) -> tuple[ManagedDevice, ToolDefinition] | None:
        """
        currently implemented considering no duplicate tool names
        """
        for device in self._devices.values():
            for definition in device.capabilities:
                if definition.name == tool_name:
                    return device, definition

        return None

    def get_tool_definitions(self) -> list[ToolDefinition]:
        """current implementation assumes no duplicate names"""
        definitions = []
        seen = set()
        for device in self._devices.values():
            for definition in device.capabilities:
                if definition.name in seen:
                    raise ValueError(f"Duplicate tool name found: {definition.name}")
                seen.add(definition.name)
                definitions.append(definition)

        return definitions

    async def refresh_capabilities(self, device_id: str) -> None:
        device = self._devices.get(device_id)

        if device is None:
            raise ValueError(f"Unknown device: {device_id}")

        device.capabilities = await device.client.get_capabilities()

    async def close(self) -> None:
        for device in self._devices.values():
            await device.client.close()

        self._devices.clear()
