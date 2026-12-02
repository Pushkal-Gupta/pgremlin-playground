"""unitext: small helpers for durations, byte sizes, number ranges, slugs and text."""

from unitext.durations import format_duration, format_duration_long, parse_duration
from unitext.ranges import collapse_ranges, parse_ranges
from unitext.sizes import format_bytes, parse_size
from unitext.slug import slugify, unique_slug
from unitext.text import common_prefix, initials, truncate

__all__ = [
    "collapse_ranges",
    "common_prefix",
    "format_bytes",
    "format_duration",
    "format_duration_long",
    "initials",
    "parse_duration",
    "parse_ranges",
    "parse_size",
    "slugify",
    "truncate",
    "unique_slug",
]

__version__ = "0.1.0"
