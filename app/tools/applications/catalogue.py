import os
from pathlib import Path

from win32com.client import Dispatch

APP_CATALOGUE: dict[str, Path] = {}


def normalize_name(name: str) -> str:
    return name.lower().replace(" ", "_")


def discover_applications() -> None:
    directories = [
        Path(os.environ["APPDATA"]) / "Microsoft/Windows/Start Menu/Programs",
        Path(os.environ["PROGRAMDATA"]) / "Microsoft/Windows/Start Menu/Programs",
    ]
    shell = Dispatch("WScript.Shell")

    for directory in directories:
        for shortcut_path in directory.rglob("*.lnk"):
            shortcut = shell.CreateShortcut(str(shortcut_path))
            executable = shortcut.TargetPath

            if not executable:
                continue

            executable_path = Path(executable)
            if not executable_path.is_file():
                continue
            if executable_path.suffix.lower() != ".exe":
                continue
            app_name = normalize_name(shortcut_path.stem)
            APP_CATALOGUE.setdefault(app_name, executable_path)


def get_available_applications() -> list[str]:
    return list(APP_CATALOGUE.keys())


discover_applications()
