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
    stats = count_words(text, stop_words=set())
    assert stats.total == expected_total


def test_counts_words_case_insensitively():
    stats = count_words("Cat cat CAT dog", stop_words=set())
    assert stats.counts["cat"] == 3
    assert stats.total == 4


def test_stop_words_are_excluded():
    stats = count_words("the cat and the dog", stop_words={"the", "and"})
    assert "the" not in stats.counts
    assert stats.total == 2


def test_count_contractions():
    stats = count_words("Don't maxwell DON'T donut don’t", stop_words=set())
    assert stats.counts["don't"] == 3
    assert "don" not in stats.counts
    assert "t" not in stats.counts
    assert stats.total == 5


def test_count_hyphens():
    stats = count_words("Well-Meaning WELL-MEaning Your meaning", stop_words=set())
    assert stats.counts["well-meaning"] == 2
    assert stats.counts["meaning"] == 1
    assert "well" not in stats.counts
    assert stats.total == 4
