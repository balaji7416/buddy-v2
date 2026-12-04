import shutil
from pathlib import Path


def create_file(path: Path, content: str) -> dict:
    with path.open("x", encoding="utf-8") as file:
        file.write(content)

    return {
        "path": str(path),
        "created": True,
    }


def create_folder(path: Path) -> dict:
    Path(path).mkdir(parents=True, exist_ok=True)

    return {
        "path": str(path),
        "created": True,
    }


def remove_file(path: Path) -> dict:
    path.unlink()

    return {
        "path": str(path),
        "removed": True,
    }


def remove_empty_folder(path: Path) -> dict:
    path.rmdir()

    return {
        "path": str(path),
        "removed": True,
    }


def remove_folder(path: Path) -> dict:
    shutil.rmtree(path)

    return {
        "path": str(path),
        "removed": True,
    }
