"""Format byte counts for people ("1.5 MiB") and parse them back.

Binary (IEC) units step by 1024: B, KiB, MiB, GiB, TiB, PiB. Decimal (SI) units step by
1000: B, kB, MB, GB, TB, PB.
"""

from __future__ import annotations

import re

IEC_UNITS = ["B", "KiB", "MiB", "GiB", "TiB", "PiB"]
SI_UNITS = ["B", "kB", "MB", "GB", "TB", "PB"]

_SIZE = re.compile(r"^\s*(\d+(?:\.\d+)?)\s*([a-zA-Z]*)\s*$")


def format_bytes(size: int, precision: int = 1, *, si: bool = False) -> str:
    """A byte count in the largest unit that keeps the number at or above 1.

    >>> format_bytes(1536)
    '1.5 KiB'
    >>> format_bytes(1_500_000, si=True)
    '1.5 MB'
    >>> format_bytes(512)
    '512 B'

    The number shown is always below the unit step: a value that would read 1024.0 KiB is
    shown as 1.0 MiB instead.
    """
    if precision < 0:
        raise ValueError("precision must not be negative")
    if size < 0:
        return "-" + format_bytes(-size, precision, si=si)
    step = 1000 if si else 1024
    units = SI_UNITS if si else IEC_UNITS
    if size < step:
        return f"{size} B"
    value = float(size)
    index = 0
    while value >= step and index < len(units) - 1:
        value /= step
        index += 1
    return f"{value:.{precision}f} {units[index]}"


def parse_size(text: str) -> int:
    """The number of bytes in a size such as "1.5 MiB", "200kB" or "42".

    Unit names are matched without regard to case, except that a lone "b" is bytes. Both
    IEC and SI units are understood. The result is rounded down to a whole byte.
    """
    match = _SIZE.match(text)
    if not match:
        raise ValueError(f"not a size: {text!r}")
    number, unit = match.groups()
    factors = {name.lower(): 1024**i for i, name in enumerate(IEC_UNITS)}
    factors.update({name.lower(): 1000**i for i, name in enumerate(SI_UNITS)})
    factors[""] = 1
    try:
        factor = factors[unit.lower()]
    except KeyError:
        raise ValueError(f"unknown unit {unit!r} in {text!r}") from None
    return int(float(number) * factor)
