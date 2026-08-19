from solution import Trie


def test_insert_and_search():
    trie = Trie()

    trie.insert("apple")

    assert trie.search("apple") is True
    assert trie.search("app") is False


def test_starts_with():
    trie = Trie()

    trie.insert("apple")

    assert trie.startsWith("app") is True
    assert trie.startsWith("apple") is True
    assert trie.startsWith("banana") is False


def test_multiple_words():
    trie = Trie()

    trie.insert("apple")
    trie.insert("application")
    trie.insert("banana")

    assert trie.search("apple") is True
    assert trie.search("application") is True
    assert trie.search("banana") is True
    assert trie.search("app") is False


def test_shared_prefix():
    trie = Trie()

    trie.insert("car")
    trie.insert("card")
    trie.insert("care")
    trie.insert("careful")

    assert trie.search("car") is True
    assert trie.search("card") is True
    assert trie.search("care") is True
    assert trie.search("careful") is True

    assert trie.startsWith("car") is True
    assert trie.startsWith("care") is True


def test_missing_words_and_prefixes():
    trie = Trie()

    trie.insert("hello")

    assert trie.search("hell") is False
    assert trie.search("world") is False
    assert trie.startsWith("hel") is True
    assert trie.startsWith("wor") is False


if __name__ == "__main__":
    test_insert_and_search()
    test_starts_with()
    test_multiple_words()
    test_shared_prefix()
    test_missing_words_and_prefixes()

    print("All tests passed!")
