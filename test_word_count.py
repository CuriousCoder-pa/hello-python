import pytest

from count_words import count_words


@pytest.mark.parametrize(
    "text, expected_total",
    [
        ("", 0),  # empty input
        ("  \n\t ", 0),  # only whitepsace
        ("123 456 !!!", 0),  # no letters
        ("hello, world! hello.", 3),  # punctuation is ignored
        ("-- dashes -- everywhere --", 2),  # stray dashes aren't words
    ],
)
def test_total_words(text, expected_total):
    _, total = count_words(text, stop_words=set())
    assert total == expected_total


def test_counts_words_case_insensitively():
    counts, total = count_words("Cat cat CAT dog", stop_words=set())
    assert counts["cat"] == 3
    assert total == 4


def test_stop_words_are_excluded():
    counts, total = count_words("the cat and the dog", stop_words={"the", "and"})
    assert "the" not in counts
    assert total == 2


def test_count_contractions():
    counts, total = count_words("Don't maxwell DON'T donut don’t", stop_words=set())
    assert counts["don't"] == 2
    assert "don" not in counts
    assert "t" not in counts
    assert total == 5


def test_count_hyphens():
    counts, total = count_words("Well-Meaning WELL-MEaning Your meaning", stop_words=set())
    assert counts["well-meaning"] == 2
    assert counts["meaning"] == 1
    assert "well" not in counts
    assert total == 4

