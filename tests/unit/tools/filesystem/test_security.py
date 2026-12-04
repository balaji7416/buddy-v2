from pathlib import Path

import pytest

from app.tools.filesystem.security import SANDBOX_ROOT, resolve_sandbox_path


def test_relative_path_resolves_inside_sandbox():
    result = resolve_sandbox_path("code/fib.py")

    assert result == SANDBOX_ROOT / "code" / "fib.py"


def test_absolute_path_inside_sandbox_is_allowed():
    path = SANDBOX_ROOT / "books"

    assert resolve_sandbox_path(str(path)) == path


def test_sandbox_root_is_rejected():
    with pytest.raises(ValueError):
        resolve_sandbox_path(str(SANDBOX_ROOT))


def test_parent_directory_escape_is_rejected():
    with pytest.raises(ValueError):
        resolve_sandbox_path("../app/main.py")


def test_absolute_path_outside_sandbox_is_rejected():
    path = SANDBOX_ROOT.parent / "app" / "main.py"

    with pytest.raises(ValueError):
        resolve_sandbox_path(str(path))
