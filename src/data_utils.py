"""Data-structure manipulation utilities."""

from __future__ import annotations

from typing import Any, Dict, Hashable, Iterable, List, Sequence, TypeVar

T = TypeVar("T")


def flatten(nested: Iterable[Any]) -> List[Any]:
    """Recursively flatten an arbitrarily nested iterable (strings are not expanded)."""
    result: List[Any] = []
    for item in nested:
        if isinstance(item, (str, bytes)):
            result.append(item)
        elif hasattr(item, "__iter__"):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result


def chunk(seq: Sequence[T], size: int) -> List[Sequence[T]]:
    """Split *seq* into chunks of *size* elements."""
    if size <= 0:
        raise ValueError("size must be positive")
    return [seq[i : i + size] for i in range(0, len(seq), size)]


def unique(seq: Sequence[Hashable]) -> List[Hashable]:
    """Return unique elements of *seq* preserving order."""
    seen: set[Hashable] = set()
    result: List[Hashable] = []
    for item in seq:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def deep_merge(base: Dict[str, Any], override: Dict[str, Any]) -> Dict[str, Any]:
    """Recursively merge *override* into *base* (returns a new dict)."""
    merged = dict(base)
    for key, value in override.items():
        if key in merged and isinstance(merged[key], dict) and isinstance(value, dict):
            merged[key] = deep_merge(merged[key], value)
        else:
            merged[key] = value
    return merged


def invert_dict(d: Dict[Hashable, Hashable]) -> Dict[Hashable, Hashable]:
    """Swap keys and values of *d*.  Raises if values are not unique."""
    inv: Dict[Hashable, Hashable] = {}
    for k, v in d.items():
        if v in inv:
            raise ValueError(f"duplicate value {v!r} for keys {inv[v]!r} and {k!r}")
        inv[v] = k
    return inv


def group_by(seq: Iterable[T], key_func: Any) -> Dict[Any, List[T]]:
    """Group elements of *seq* by the result of *key_func*."""
    groups: Dict[Any, List[T]] = {}
    for item in seq:
        k = key_func(item)
        groups.setdefault(k, []).append(item)
    return groups


def frequency(seq: Iterable[Hashable]) -> Dict[Hashable, int]:
    """Return a frequency map of elements in *seq*."""
    counts: Dict[Hashable, int] = {}
    for item in seq:
        counts[item] = counts.get(item, 0) + 1
    return counts
