import pytest

from unitext import format_bytes, parse_size


@pytest.mark.parametrize(
    ("size", "kwargs", "text"),
    [
        (0, {}, "0 B"),
        (512, {}, "512 B"),
        (1023, {}, "1023 B"),
        (1024, {}, "1.0 KiB"),
        (1536, {}, "1.5 KiB"),
        (10 * 1024**3, {}, "10.0 GiB"),
        (1536, {"precision": 2}, "1.50 KiB"),
        (1_500_000, {"si": True}, "1.5 MB"),
        (999, {"si": True}, "999 B"),
        (-2048, {}, "-2.0 KiB"),
        (1024**6, {}, "1024.0 PiB"),
    ],
)
def test_format_bytes(size, kwargs, text):
    assert format_bytes(size, **kwargs) == text


def test_format_bytes_rejects_negative_precision():
    with pytest.raises(ValueError):
        format_bytes(10, -1)


@pytest.mark.parametrize(
    ("text", "size"),
    [
        ("42", 42),
        ("42 B", 42),
        ("1 KiB", 1024),
        ("1.5 MiB", 1_572_864),
        ("200kB", 200_000),
        ("2 gb", 2_000_000_000),
        (" 3 GiB ", 3 * 1024**3),
    ],
)
def test_parse_size(text, size):
    assert parse_size(text) == size


@pytest.mark.parametrize("text", ["", "MiB", "1.2.3 KiB", "5 parsecs", "-1 KiB"])
def test_parse_size_rejects(text):
    with pytest.raises(ValueError):
        parse_size(text)
