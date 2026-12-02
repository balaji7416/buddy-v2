from pathlib import Path


def create_file(path: Path, content: str) -> dict:
    with path.open("x", encoding="utf-8") as file:
        file.write(content)

    return {
        "path": str(path),
        "created": True,
    }
