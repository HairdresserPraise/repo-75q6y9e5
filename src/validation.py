"""Input validation helpers."""

from __future__ import annotations

import re
from typing import Optional


def is_email(value: str) -> bool:
    """Return ``True`` if *value* looks like a valid email address."""
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.match(pattern, value))


def is_url(value: str) -> bool:
    """Return ``True`` if *value* looks like a valid HTTP(S) URL."""
    pattern = r"^https?://[^\s/$.?#].[^\s]*$"
    return bool(re.match(pattern, value))


def is_ipv4(value: str) -> bool:
    """Return ``True`` if *value* is a valid IPv4 address."""
    parts = value.split(".")
    if len(parts) != 4:
        return False
    for part in parts:
        if not part.isdigit():
            return False
        num = int(part)
        if num < 0 or num > 255:
            return False
        if part != str(num):
            return False
    return True


def is_hex_color(value: str) -> bool:
    """Return ``True`` if *value* is a valid hex colour code (#RGB or #RRGGBB)."""
    return bool(re.match(r"^#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})$", value))


def is_strong_password(
    password: str,
    min_length: int = 8,
    require_upper: bool = True,
    require_lower: bool = True,
    require_digit: bool = True,
    require_special: bool = True,
) -> bool:
    """Check whether *password* satisfies the given strength requirements."""
    if len(password) < min_length:
        return False
    if require_upper and not re.search(r"[A-Z]", password):
        return False
    if require_lower and not re.search(r"[a-z]", password):
        return False
    if require_digit and not re.search(r"\d", password):
        return False
    if require_special and not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        return False
    return True


def is_in_range(
    value: float,
    low: Optional[float] = None,
    high: Optional[float] = None,
    inclusive: bool = True,
) -> bool:
    """Return ``True`` if *value* is within the given range."""
    if inclusive:
        if low is not None and value < low:
            return False
        if high is not None and value > high:
            return False
    else:
        if low is not None and value <= low:
            return False
        if high is not None and value >= high:
            return False
    return True


def sanitize_html(text: str) -> str:
    """Strip HTML tags from *text*."""
    return re.sub(r"<[^>]+>", "", text)


def is_iso_date(value: str) -> bool:
    """Return ``True`` if *value* matches the ISO 8601 date format ``YYYY-MM-DD``."""
    if not re.match(r"^\d{4}-\d{2}-\d{2}$", value):
        return False
    parts = value.split("-")
    year, month, day = int(parts[0]), int(parts[1]), int(parts[2])
    if month < 1 or month > 12:
        return False
    days_in_month = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if year % 4 == 0 and (year % 100 != 0 or year % 400 == 0):
        days_in_month[2] = 29
    return 1 <= day <= days_in_month[month]
