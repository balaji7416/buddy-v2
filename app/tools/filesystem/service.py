import shutil
import stat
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


def is_hidden(path: Path) -> bool:
    if path.name.startswith("."):
        return True

    hidden_attribute = getattr(stat, "FILE_ATTRIBUTE_HIDDEN", 0)

    if hidden_attribute:
        attributes = path.stat(follow_symlinks=False).st_file_attributes
        return bool(attributes & hidden_attribute)

    return False


def list_directory(path: Path, include_hidden: bool, recursive: bool) -> dict:
    entries = []
    directories = [path]

    while directories:
        curdir = directories.pop()

        children = sorted(
            curdir.iterdir(),
            key=lambda x: x.name.casefold(),
        )

        child_directories = []

        for entry in children:
            if not include_hidden and is_hidden(entry):
                continue

            if entry.is_symlink():
                entry_type = "symlink"
                size = None
            elif entry.is_dir():
                entry_type = "directory"
                size = None

                if recursive:
                    child_directories.append(entry)
            elif entry.is_file():
                entry_type = "file"
                size = entry.stat(follow_symlinks=False).st_size

            else:
                entry_type = "other"
                size = None

            entries.append(
                {
                    "name": entry.name,
                    "path": str(entry),
                    "type": entry_type,
                    "size": size,
                }
            )
        directories.extend(reversed(child_directories))

    return {
        "path": str(path),
        "entries": entries,
    }


def read_file(path: Path, start_line: int = 1, end_line: int | None = None) -> dict:
    MAX_FILE_SIZE = 1024 * 1024  # 1MB
    MAX_OUTPUT_SIZE = 100 * 1024  # 100 KB
    if not path.is_file():
        raise ValueError("The requested path is not a file.")

    if path.stat().st_size > MAX_FILE_SIZE:
        raise ValueError("File exceeds the maximum allowed size. ")

    with path.open("r", encoding="utf-8") as file:
        lines = file.readlines()

    total_lines = len(lines)
    selected_lines = lines[start_line - 1 : end_line]
    content = "".join(selected_lines)

    encoded_content = content.encode("utf-8")
    truncated = len(encoded_content) > MAX_OUTPUT_SIZE

    if truncated:
        content = encoded_content[:MAX_OUTPUT_SIZE].decode("utf-8", errors="ignore")
    actual_end_line = min(
        end_line if end_line is not None else total_lines,
        total_lines,
    )
    return {
        "path": str(path),
        "content": content,
        "start_line": start_line,
        "end_line": actual_end_line,
        "total_lines": total_lines,
        "truncated": truncated,
    }
