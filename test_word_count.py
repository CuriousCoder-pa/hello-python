from count_words import count_words


def test_counts_words_case_insensitively():
    counts, total = count_words("Cat cat CAT dog", stop_words=set())
    assert counts["cat"] == 3
    assert total == 4


def test_stop_words_are_excluded():
    counts, total = count_words("the cat and the dog", stop_words={"the", "and"})
    assert "the" not in counts
    assert total == 2


def test_count_contractions():
    counts, total = count_words("Don't maxwell DON'T donut", stop_words=set())
    assert counts["don't"] == 2
    assert total == 4

def test_count_hyphens():
    counts, total = count_words("Well-Meaning WELL-MEaning Your meaning", stop_words=set())
    assert counts["well-meaning"] == 2
    assert "well" not in counts 

