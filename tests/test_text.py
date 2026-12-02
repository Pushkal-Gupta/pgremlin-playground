import pytest

from unitext import common_prefix, initials, truncate


@pytest.mark.parametrize(
    ("text", "width", "out"),
    [
        ("short", 10, "short"),
        ("The quick brown fox", 12, "The quick..."),
        ("The quick brown fox", 19, "The quick brown fox"),
        ("abcdefghij", 8, "abcde..."),
        ("The quick brown fox", 16, "The quick..."),
    ],
)
def test_truncate(text, width, out):
    assert truncate(text, width) == out
    assert len(truncate(text, width)) <= width


def test_truncate_custom_ellipsis():
    assert truncate("The quick brown fox", 10, ellipsis="\u2026") == "The quick\u2026"


def test_truncate_rejects_tiny_width():
    with pytest.raises(ValueError):
        truncate("anything", 2)


@pytest.mark.parametrize(
    ("name", "out"),
    [
        ("ada lovelace", "AL"),
        ("Jean-Luc Picard", "JLP"),
        ("  ", ""),
        ("a b c d", "ABC"),
    ],
)
def test_initials(name, out):
    assert initials(name) == out


@pytest.mark.parametrize(
    ("strings", "out"),
    [
        (["interspecies", "interstellar", "interstate"], "inters"),
        (["dog"], "dog"),
        (["dog", "cat"], ""),
        (["abc", "ab"], "ab"),
        (["", "abc"], ""),
        ([], ""),  # New test: empty list
    ],
)
def test_common_prefix(strings, out):
    assert common_prefix(strings) == out
