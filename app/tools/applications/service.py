import subprocess
from pathlib import Path


def open_application(path: Path, args: list[str]) -> dict:
    subprocess.Popen(
        [str(path), *args],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )

    return {"message": "application opened."}
