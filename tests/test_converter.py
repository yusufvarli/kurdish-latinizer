from converter import latin_to_arabic, arabic_to_latin, split_sentence


def test_split_sentence_basic():
    assert split_sentence("merhaba dünya") == ["merhaba", "dünya"]


def test_split_sentence_extra_spaces():
    assert split_sentence("  hello  world  ") == ["hello", "world"]


def test_latin_to_arabic_single_word():
    assert latin_to_arabic("ser") == "سەر"


def test_latin_to_arabic_sentence():
    result = latin_to_arabic("av û nan")
    assert result == "اڤ وو نان"


def test_arabic_to_latin_single_word():
    assert arabic_to_latin("سەر") == "ser"


def test_roundtrip_latin():
    original = "mala min"
    assert arabic_to_latin(latin_to_arabic(original)) == original
