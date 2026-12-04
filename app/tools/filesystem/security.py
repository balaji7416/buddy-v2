from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[3]

SANDBOX_ROOT = (PROJECT_ROOT / "sandbox").resolve()


def resolve_sandbox_path(raw_path: str) -> Path:
    """Resolve a provided path and ensure it stays inside the sandbox"""
    path = Path(raw_path).expanduser()

    if not path.is_absolute():
        path = SANDBOX_ROOT / path

    resolved_path = path.resolve()

    if resolved_path == SANDBOX_ROOT:
        raise ValueError("The sandbox root cannot be accessed directly.")

    if not resolved_path.is_relative_to(SANDBOX_ROOT):
        raise ValueError("Access denied: path is outside the sandbox.")

    return resolved_path
