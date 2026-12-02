"""Small string helpers: truncation, initials and common prefixes."""

from __future__ import annotations

from collections.abc import Sequence


def truncate(text: str, width: int, *, ellipsis: str = "...") -> str:
    """`text` cut to at most `width` characters, ending in `ellipsis` when it was cut.

    >>> truncate("The quick brown fox", 12)
    'The quick...'
    >>> truncate("short", 10)
    'short'

    The cut falls at a word boundary when there is one; otherwise it is hard.
    """
    if width < len(ellipsis):
        raise ValueError("width must leave room for the ellipsis")
    if len(text) <= width:
        return text
    room = width - len(ellipsis)
    cut = text[:room]
    if text[room : room + 1] not in ("", " ") and " " in cut:
        cut = cut[: cut.rindex(" ")]
    return cut.rstrip() + ellipsis


def initials(name: str, *, limit: int = 3) -> str:
    """Upper-case initials of the words in a name, at most `limit` of them.

    >>> initials("ada lovelace")
    'AL'
    >>> initials("  ")
    ''

    Hyphenated parts count as words: "Jean-Luc Picard" gives "JLP".
    """
    words = name.replace("-", " ").split()
    return "".join(w[0].upper() for w in words[:limit])


def common_prefix(strings: Sequence[str]) -> str:
    """The longest prefix shared by every string.

    >>> common_prefix(["interspecies", "interstellar", "interstate"])
    'inters'
    >>> common_prefix(["dog"])
    'dog'

    With no strings at all there is nothing shared, and the result is "".
    """
    if not strings:
        return ""

    first = strings[0]
    for i, ch in enumerate(first):
        for other in strings[1:]:
            if i >= len(other) or other[i] != ch:
                return first[:i]
    return first
