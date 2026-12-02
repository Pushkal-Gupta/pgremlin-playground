"""URL slugs from titles: "Hello, World!" becomes "hello-world"."""

from __future__ import annotations

import re
import unicodedata
from collections.abc import Container


def slugify(title: str, *, sep: str = "-", max_length: int | None = None) -> str:
    """A lower-case ASCII slug for a title.

    >>> slugify("Hello, World!")
    'hello-world'
    >>> slugify("Crème brûlée")
    'creme-brulee'

    Accented Latin letters lose their accents and keep the letter. Characters with no ASCII
    form are dropped. Runs of anything other than a letter or digit become one `sep`, and
    there is no `sep` at either end. With `max_length`, the slug is cut at the last `sep`
    that keeps it within the limit, or hard at the limit when a single word is too long.
    """
    if not sep or any(ch.isalnum() for ch in sep):
        raise ValueError("sep must be non-empty punctuation")

    text = unicodedata.normalize("NFKD", title)
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    text = text.encode("ascii", "ignore").decode("ascii").lower()

    slug = re.sub(r"[^a-z0-9]+", sep, text).strip(sep)

    if max_length is not None and len(slug) > max_length:
        if max_length < 1:
            raise ValueError("max_length must be at least 1")
        cut = slug[:max_length]
        if slug[max_length : max_length + len(sep)] != sep and sep in cut:
            cut = cut[: cut.rindex(sep)]
        slug = cut.strip(sep)

    return slug


def unique_slug(title: str, taken: Container[str], *, sep: str = "-") -> str:
    """slugify(title), with "-2", "-3" and so on added until it is not in `taken`.

    >>> unique_slug("Notes", {"notes", "notes-2"})
    'notes-3'

    An empty slug becomes "untitled" first.
    """
    base = slugify(title, sep=sep) or "untitled"
    candidate = base
    n = 2
    while candidate in taken:
        candidate = f"{base}{sep}{n}"
        n += 1
    return candidate
