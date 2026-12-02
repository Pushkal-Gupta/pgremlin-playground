"""Number ranges as people type them in print dialogs: "1-3,5,8-".

A range list is a comma-separated list of items. Each item is a number ("5"), a closed range
("1-3", both ends included), or an open range ("8-") that runs to an upper limit given by
the caller, that limit included.
"""

from __future__ import annotations


def _number(text: str, item: str) -> int:
    if not text.strip().isdigit():
        raise ValueError(f"bad range item {item!r}")
    return int(text)


def parse_ranges(text: str, *, upper: int | None = None) -> list[int]:
    """The sorted numbers a range list names, each once.

    >>> parse_ranges("1-3,5")
    [1, 2, 3, 5]
    >>> parse_ranges("8-", upper=10)
    [8, 9, 10]

    An open range needs `upper`. A closed range written backwards ("5-3") is an error, and
    so is any number above `upper` when it is given. Blank items are ignored.
    """
    found: set[int] = set()
    for raw in text.split(","):
        item = raw.strip()
        if not item:
            continue
        if "-" not in item:
            found.add(_number(item, item))
            continue
        left, _, right = item.partition("-")
        start = _number(left, item)
        if right.strip():
            end = _number(right, item)
            if end < start:
                raise ValueError(f"range {item!r} runs backwards")
            found.update(range(start, end + 1))
        else:
            if upper is None:
                raise ValueError(f"open range {item!r} needs an upper limit")
            found.update(range(start, upper))
    if upper is not None and any(n > upper for n in found):
        raise ValueError(f"{text!r} goes past the upper limit {upper}")
    return sorted(found)


def collapse_ranges(numbers: list[int]) -> str:
    """The shortest range list for some numbers, the inverse of parse_ranges.

    >>> collapse_ranges([5, 1, 2, 3])
    '1-3,5'
    >>> collapse_ranges([])
    ''
    """
    ordered = sorted(set(numbers))
    if not ordered:
        return ""
    items: list[str] = []
    start = prev = ordered[0]
    for n in [*ordered[1:], None]:
        if n is not None and n == prev + 1:
            prev = n
            continue
        items.append(str(start) if start == prev else f"{start}-{prev}")
        if n is not None:
            start = prev = n
    return ",".join(items)
