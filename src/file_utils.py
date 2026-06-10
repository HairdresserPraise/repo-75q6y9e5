"""File-system utility helpers."""

from __future__ import annotations

import csv
import json
import os
from pathlib import Path
from typing import Any, Dict, List, Optional, Union


def read_text(path: Union[str, Path], encoding: str = "utf-8") -> str:
    """Read and return the text content of *path*."""
    return Path(path).read_text(encoding=encoding)


def write_text(path: Union[str, Path], content: str, encoding: str = "utf-8") -> None:
    """Write *content* to *path*, creating parent directories as needed."""
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding=encoding)


def read_json(path: Union[str, Path]) -> Any:
    """Read a JSON file and return the parsed object."""
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def write_json(
    path: Union[str, Path], data: Any, indent: int = 2, sort_keys: bool = False
) -> None:
    """Write *data* as JSON to *path*."""
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=indent, sort_keys=sort_keys)


def read_csv(
    path: Union[str, Path], delimiter: str = ","
) -> List[Dict[str, str]]:
    """Read a CSV file and return a list of row dicts."""
    with open(path, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f, delimiter=delimiter)
        return list(reader)


def write_csv(
    path: Union[str, Path],
    rows: List[Dict[str, Any]],
    fieldnames: Optional[List[str]] = None,
    delimiter: str = ",",
) -> None:
    """Write *rows* (list of dicts) to a CSV file at *path*."""
    if not rows:
        return
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = fieldnames or list(rows[0].keys())
    with open(p, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, delimiter=delimiter)
        writer.writeheader()
        writer.writerows(rows)


def list_files(
    directory: Union[str, Path],
    pattern: str = "*",
    recursive: bool = False,
) -> List[Path]:
    """Return paths matching *pattern* under *directory*."""
    d = Path(directory)
    if recursive:
        return sorted(d.rglob(pattern))
    return sorted(d.glob(pattern))


def ensure_dir(path: Union[str, Path]) -> Path:
    """Create *path* (and parents) if it doesn't exist; return the ``Path``."""
    p = Path(path)
    p.mkdir(parents=True, exist_ok=True)
    return p


def file_size(path: Union[str, Path]) -> int:
    """Return the size of *path* in bytes."""
    return os.path.getsize(path)


def safe_delete(path: Union[str, Path]) -> bool:
    """Delete *path* if it exists; return ``True`` if it was removed."""
    p = Path(path)
    if p.is_file():
        p.unlink()
        return True
    return False
