from dataclasses import dataclass

from app.devices.client import DeviceClient
from buddy_contracts.tools import ToolDefinition


@dataclass
class ConnectedDevice:
    device_id: str
    user_id: str
    name: str
    client: DeviceClient
    capabilities: list[ToolDefinition]


class DeviceManager:
    def __init__(self):
        self._devices: dict[str, ConnectedDevice] = {}

    def register(self, device: ConnectedDevice) -> None:
        if device.device_id in self._devices:
            raise ValueError(f"Device already connected: {device.device_id}")

        self._devices[device.device_id] = device

    def unregister(self, device_id: str, client: DeviceClient) -> None:
        device = self._devices.get(device_id)

        if device is not None and device.client is client:
            del self._devices[device_id]

    def get_device(self, device_id: str, user_id: str) -> ConnectedDevice | None:
        device = self._devices.get(device_id)

        if device is None or device.user_id != user_id:
            return None

        return device

    def get_user_devices(self, user_id: str) -> list[ConnectedDevice]:
        return [
            device for device in self._devices.values() if device.user_id == user_id
        ]

    def get_tool_provider(
        self, user_id: str, tool_name: str
    ) -> tuple[ConnectedDevice, ToolDefinition] | None:
        for device in self.get_user_devices(user_id):
            for definition in device.capabilities:
                if definition.name == tool_name:
                    return device, definition

        return None

    def get_tool_definitions(self, user_id: str) -> list[ToolDefinition]:
        definitions = []
        seen = set()

        for device in self.get_user_devices(user_id):
            for definition in device.capabilities:
                if definition.name in seen:
                    raise ValueError(f"Duplicate tool name found: {definition.name}")

                seen.add(definition.name)
                definitions.append(definition)

        return definitions
