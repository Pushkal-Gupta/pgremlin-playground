import pytest

from unitext import format_duration, format_duration_long, parse_duration


@pytest.mark.parametrize(
    ("text", "seconds"),
    [
        ("45s", 45),
        ("1h30m", 5400),
        ("2d4h", 187_200),
        ("1d1h1m1s", 90_061),
        (" 10M ", 600),
        ("-45s", -45),
        ("0s", 0),
    ],
)
def test_parse_duration(text, seconds):
    assert parse_duration(text) == seconds


@pytest.mark.parametrize("text", ["", "h", "1x", "1h1h", "30m1h", "1.5h", "1h 30m", "--1s"])
def test_parse_duration_rejects(text):
    with pytest.raises(ValueError):
        parse_duration(text)


@pytest.mark.parametrize(
    ("seconds", "text"),
    [(0, "0s"), (45, "45s"), (60, "1m"), (5400, "1h30m"), (86_400, "1d"), (90_061, "1d1h1m1s")],
)
def test_format_duration(seconds, text):
    assert format_duration(seconds) == text


@pytest.mark.parametrize("seconds", [1, 59, 3600, 3661, 987_654])
def test_format_then_parse_round_trips(seconds):
    assert parse_duration(format_duration(seconds)) == seconds


def test_format_duration_rejects_non_int():
    with pytest.raises(TypeError):
        format_duration(1.5)  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        format_duration(True)


@pytest.mark.parametrize(
    ("seconds", "kwargs", "text"),
    [
        (0, {}, "0 seconds"),
        (1, {}, "1 second"),
        (5400, {}, "1 hour 30 minutes"),
        (93_784, {}, "1 day 2 hours"),
        (93_784, {"max_parts": 4}, "1 day 2 hours 3 minutes 4 seconds"),
        (-120, {}, "minus 2 minutes"),
    ],
)
def test_format_duration_long(seconds, kwargs, text):
    assert format_duration_long(seconds, **kwargs) == text


def test_format_duration_long_needs_a_part():
    with pytest.raises(ValueError):
        format_duration_long(10, max_parts=0)
