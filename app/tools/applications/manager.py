import os
from dataclasses import dataclass
from pathlib import Path

from win32com.client import Dispatch


@dataclass(frozen=True)
class Application:
    name: str
    executable: Path


class ApplicationDiscovery:
    def discover(self) -> list[Application]:
        pass


class WindowsApplicationDiscovery(ApplicationDiscovery):
    def discover(self) -> list[Application]:
        directories = []

        for variable in ("APPDATA", "PROGRAMDATA"):
            value = os.getenv(variable)

            if value:
                directories.append(
                    Path(value) / "Microsoft/Windows/Start Menu/Programs"
                )

        shell = Dispatch("WScript.shell")
        applications = []
        seen_paths = set()

        for directory in directories:
            if not directory.is_dir():
                continue

            for shortcut_path in directory.rglob("*.lnk"):
                try:
                    shortcut = shell.CreateShortcut(str(shortcut_path))
                    target = Path(os.path.expandvars(shortcut.TargetPath))

                    if not target.is_file():
                        continue
                    if target.suffix.lower() != ".exe":
                        continue

                    normalized_path = str(target.resolve()).casefold()

                    if normalized_path in seen_paths:
                        continue

                    seen_paths.add(normalized_path)

                    applications.append(
                        Application(
                            name=shortcut_path.stem.lower().replace(" ", "_"),
                            executable=target.resolve(),
                        )
                    )
                except (OSError, ValueError):
                    continue

        return applications


class ApplicationManager:
    def __init__(self, discovery: ApplicationDiscovery):
        self._discovery = discovery
        self._applications: dict[str, Application] = {}

    def initialize(self) -> None:
        self.refresh()

    def refresh(self) -> None:
        discovered = self._discovery.discover()

        updated = {app.name: app for app in discovered}

        self._applications = updated

    def get(self, name: str) -> Application | None:
        return self._applications.get(
            self._normalize_name(name),
        )

    def list_all(self) -> list[Application]:
        return list(self._applications.values())

    @staticmethod
    def _normalize_name(name: str) -> str:
        return name.strip().lower().replace(" ", "_")
