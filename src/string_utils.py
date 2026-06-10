"""String manipulation utilities."""

from __future__ import annotations

import re
from typing import List


def reverse(s: str) -> str:
    """Return *s* reversed."""
    return s[::-1]


def is_palindrome(s: str) -> bool:
    """Check if *s* is a palindrome (case-insensitive, ignoring non-alphanumerics)."""
    cleaned = re.sub(r"[^a-zA-Z0-9]", "", s).lower()
    return cleaned == cleaned[::-1]


def truncate(s: str, max_length: int, suffix: str = "...") -> str:
    """Truncate *s* to *max_length* characters, appending *suffix* when truncated."""
    if max_length < 0:
        raise ValueError("max_length must be non-negative")
    if len(s) <= max_length:
        return s
    if max_length <= len(suffix):
        return s[:max_length]
    return s[: max_length - len(suffix)] + suffix


def slugify(text: str) -> str:
    """Convert *text* to a URL-friendly slug."""
    text = text.lower().strip()
    text = re.sub(r"[^\w\s-]", "", text)
    text = re.sub(r"[\s_]+", "-", text)
    text = re.sub(r"-+", "-", text)
    return text.strip("-")


def word_count(text: str) -> int:
    """Return the number of whitespace-separated words in *text*."""
    return len(text.split()) if text.strip() else 0


def camel_to_snake(name: str) -> str:
    """Convert a camelCase or PascalCase *name* to snake_case."""
    s1 = re.sub(r"(.)([A-Z][a-z]+)", r"\1_\2", name)
    return re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", s1).lower()


def snake_to_camel(name: str, pascal: bool = False) -> str:
    """Convert a snake_case *name* to camelCase (or PascalCase when *pascal* is ``True``)."""
    parts = name.split("_")
    if pascal:
        return "".join(p.capitalize() for p in parts)
    return parts[0] + "".join(p.capitalize() for p in parts[1:])


def wrap(text: str, width: int = 72) -> List[str]:
    """Wrap *text* into lines of at most *width* characters."""
    if width <= 0:
        raise ValueError("width must be positive")
    words = text.split()
    lines: List[str] = []
    current_line: List[str] = []
    current_length = 0
    for word in words:
        if current_line and current_length + 1 + len(word) > width:
            lines.append(" ".join(current_line))
            current_line = [word]
            current_length = len(word)
        else:
            current_line.append(word)
            current_length += (1 if current_line[:-1] else 0) + len(word)
    if current_line:
        lines.append(" ".join(current_line))
    return lines
