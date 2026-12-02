import pytest

from unitext import slugify, unique_slug


@pytest.mark.parametrize(
    ("title", "slug"),
    [
        ("Hello, World!", "hello-world"),
        ("  many   spaces  ", "many-spaces"),
        ("Python 3.12 is out", "python-3-12-is-out"),
        ("Crème brûlée", "creme-brulee"),
        ("Éléphant café", "elephant-cafe"),
        ("---", ""),
        ("", ""),
        ("\ufb01ne print", "fine-print"),
        ("\u65e5\u672c rocks", "rocks"),
    ],
)
def test_slugify(title, slug):
    assert slugify(title) == slug


def test_slugify_separator():
    assert slugify("Hello World", sep="_") == "hello_world"


@pytest.mark.parametrize("sep", ["", "x", "1"])
def test_slugify_rejects_bad_separator(sep):
    with pytest.raises(ValueError):
        slugify("a b", sep=sep)


@pytest.mark.parametrize(
    ("max_length", "slug"),
    [
        (100, "the-quick-brown-fox"),
        (13, "the-quick"),
        (15, "the-quick-brown"),
        (2, "th"),
    ],
)
def test_slugify_max_length(max_length, slug):
    assert slugify("The quick brown fox", max_length=max_length) == slug


def test_unique_slug():
    assert unique_slug("Notes", set()) == "notes"
    assert unique_slug("Notes", {"notes", "notes-2"}) == "notes-3"
    assert unique_slug("!!!", {"untitled"}) == "untitled-2"
