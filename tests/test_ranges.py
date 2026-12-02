import pytest

from unitext import collapse_ranges, parse_ranges


@pytest.mark.parametrize(
    ("text", "numbers"),
    [
        ("5", [5]),
        ("1-3", [1, 2, 3]),
        ("1-3,5", [1, 2, 3, 5]),
        ("3,1,2,3", [1, 2, 3]),
        ("1-3,2-4", [1, 2, 3, 4]),
        (" 7 , 9 ", [7, 9]),
        ("4-4", [4]),
        ("", []),
        ("1,,2", [1, 2]),
    ],
)
def test_parse_ranges(text, numbers):
    assert parse_ranges(text) == numbers


def test_parse_ranges_within_upper():
    assert parse_ranges("1-3,7", upper=7) == [1, 2, 3, 7]


@pytest.mark.parametrize("text", ["a", "1-b", "5-3", "-3", "1-2-3", "8-"])
def test_parse_ranges_rejects(text):
    with pytest.raises(ValueError):
        parse_ranges(text)


def test_parse_ranges_rejects_past_upper():
    with pytest.raises(ValueError):
        parse_ranges("1-12", upper=10)


@pytest.mark.parametrize(
    ("numbers", "text"),
    [([], ""), ([4], "4"), ([5, 1, 2, 3], "1-3,5"), ([1, 3, 5], "1,3,5"), ([2, 2, 3], "2-3")],
)
def test_collapse_ranges(numbers, text):
    assert collapse_ranges(numbers) == text


def test_collapse_then_parse_round_trips():
    numbers = [1, 2, 3, 7, 9, 10, 11, 20]
    assert parse_ranges(collapse_ranges(numbers)) == numbers
