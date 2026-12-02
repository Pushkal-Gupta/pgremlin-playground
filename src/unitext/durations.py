"""Parse and format durations written like "1h30m", "45s" or "2d4h".

A duration string is one or more parts, each a whole number followed by a unit, largest
unit first, each unit at most once. The units are d (days), h (hours), m (minutes) and
s (seconds). A leading minus makes the whole duration negative.
"""

from __future__ import annotations

import re

UNITS: dict[str, int] = {"d": 86_400, "h": 3_600, "m": 60, "s": 1}
LONG_NAMES: dict[str, str] = {"d": "day", "h": "hour", "m": "minute", "s": "second"}

_WHOLE = re.compile(r"^-?(?:\d+[dhms])+$")
_PART = re.compile(r"(\d+)([dhms])")


def parse_duration(text: str) -> int:
    """The number of seconds in a duration string.

    >>> parse_duration("1h30m")
    5400
    >>> parse_duration("-45s")
    -45

    Surrounding whitespace and upper-case units are accepted. Anything else, including an
    empty string, a repeated unit or units out of order, raises ValueError.
    """
    cleaned = text.strip().lower()
    if not _WHOLE.match(cleaned):
        raise ValueError(f"not a duration: {text!r}")
    order = list(UNITS)
    seen: list[str] = []
    total = 0
    for amount, unit in _PART.findall(cleaned):
        if unit in seen:
            raise ValueError(f"unit {unit!r} appears twice in {text!r}")
        if seen and order.index(unit) < order.index(seen[-1]):
            raise ValueError(f"units out of order in {text!r}; write the largest first")
        seen.append(unit)
        total += int(amount) * UNITS[unit]
    return -total if cleaned.startswith("-") else total


def _split(seconds: int) -> list[tuple[int, str]]:
    """(count, unit) pairs for a number of seconds, largest unit first, zeros left out."""
    parts: list[tuple[int, str]] = []
    rest = seconds
    for unit, size in UNITS.items():
        count, rest = divmod(rest, size)
        if count:
            parts.append((count, unit))
    return parts


def format_duration(seconds: int) -> str:
    """The compact form of a number of seconds, the inverse of parse_duration.

    >>> format_duration(5400)
    '1h30m'
    >>> format_duration(0)
    '0s'

    A negative number of seconds gives a negative duration: -90 is "-1m30s".
    """
    if not isinstance(seconds, int) or isinstance(seconds, bool):
        raise TypeError("seconds must be an int")
    if seconds == 0:
        return "0s"
    sign = "-" if seconds < 0 else ""
    return sign + "".join(f"{count}{unit}" for count, unit in _split(seconds))


def format_duration_long(seconds: int, *, max_parts: int = 2) -> str:
    """A readable form such as "1 hour 30 minutes", keeping the largest `max_parts` units.

    >>> format_duration_long(93_784)
    '1 day 2 hours'
    >>> format_duration_long(1, max_parts=3)
    '1 second'
    """
    if max_parts < 1:
        raise ValueError("max_parts must be at least 1")
    if seconds == 0:
        return "0 seconds"
    if seconds < 0:
        return "minus " + format_duration_long(-seconds, max_parts=max_parts)
    words = []
    for count, unit in _split(seconds)[:max_parts]:
        name = LONG_NAMES[unit]
        words.append(f"{count} {name}" + ("" if count == 1 else "s"))
    return " ".join(words)
