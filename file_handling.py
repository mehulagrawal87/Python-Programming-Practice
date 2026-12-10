"""File handling module demonstrating safe text file operations and exception handling."""

from __future__ import annotations

from pathlib import Path


def _resolve_path(filepath: str) -> Path:
    """Validate and convert a string filepath into a Path object."""
    cleaned = filepath.strip()
    if not cleaned:
        raise ValueError("File path cannot be empty.")
    return Path(cleaned)


def _ensure_not_directory(path: Path) -> None:
    """Raise IsADirectoryError if path points to an existing directory."""
    if path.exists() and path.is_dir():
        raise IsADirectoryError(f"'{path}' is a directory, not a text file.")


def create_file(filepath: str, content: str = "", overwrite: bool = False) -> Path:
    """Create a text file with optional initial content.

    Raises FileExistsError if the file already exists and overwrite is False.
    """
    path = _resolve_path(filepath)
    _ensure_not_directory(path)
    if path.exists() and not overwrite:
        raise FileExistsError(f"File '{path}' already exists.")

    if path.parent and not path.parent.exists():
        path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", encoding="utf-8") as file:
        file.write(content)
    return path


def write_file(filepath: str, content: str) -> int:
    """Write text to a file (creating or overwriting it) and return characters written."""
    path = _resolve_path(filepath)
    _ensure_not_directory(path)
    if path.parent and not path.parent.exists():
        path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", encoding="utf-8") as file:
        return file.write(content)


def read_file(filepath: str) -> str:
    """Read and return the entire text content of a file.

    Raises FileNotFoundError if the file does not exist.
    """
    path = _resolve_path(filepath)
    if not path.exists():
        raise FileNotFoundError(f"File '{path}' was not found.")
    _ensure_not_directory(path)

    with path.open("r", encoding="utf-8") as file:
        return file.read()


def append_to_file(
    filepath: str,
    content: str,
    create_if_missing: bool = False,
) -> int:
    """Append text to an existing file and return characters written.

    By default raises FileNotFoundError if the file does not exist so callers
    can handle missing files explicitly.
    """
    path = _resolve_path(filepath)
    if not path.exists() and not create_if_missing:
        raise FileNotFoundError(f"File '{path}' was not found.")
    _ensure_not_directory(path)

    if path.parent and not path.parent.exists():
        path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("a", encoding="utf-8") as file:
        return file.write(content)


if __name__ == "__main__":
    print("File handling module ready.")
