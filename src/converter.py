import re

latin_test_string = r"""Her ku havîn tê çalakî kêm dibin, lê dîsa jî hin çalakî hene. Me ew dan hev."""
arabic_test_string = r"""ھەر کو ھاڤین تێ چالاکی کێم دئبئن, لێ دیسا ژی ھئن چالاکی ھەنە. مە ەو دان ھەڤ"""

letters = {
    "a" : "ا", "b" : "ب", "c" : "ج", "ç" : "چ", "d" : "د",
    "e" : "ە", "ê" : "ێ", "f" : "ف", "g" : "گ", "h" : "ھ",
    "i" : "ئ", "î" : "ی", "j" : "ژ", "k" : "ک", "l" : "ل",
    "ł" : "ڵ", "m" : "م", "n" : "ن", "ň" : "نگ", "o" : "ۆ",
    "p" : "پ", "q" : "ق", "r" : "ر", "ř" : "ڕ", "s" : "س",
    "ş" : "ش", "t" : "ت", "u" : "و", "û" : "وو", "ü" : "ۊ",
    "v" : "ڤ", "w" : "و", "x" : "خ", "y" : "ی", "z" : "ز",
}
arabic_to_latin_letters = {v: k for k, v in letters.items()}


def latin_to_arabic(text: str) -> str:
    words = split_sentence(text)
    converted_words = []
    for word in words:
        converted_word = ""
        for letter in word:
            lower_letter = letter.lower()
            converted_word += letters.get(lower_letter, letter)
        converted_words.append(converted_word)
    return " ".join(converted_words)


def arabic_to_latin(text: str) -> str:
    words = split_sentence(text)
    converted_words = []
    for word in words:
        converted_word = ""
        for letter in word:
            converted_word += arabic_to_latin_letters.get(letter, letter)
        converted_words.append(converted_word)
    return " ".join(converted_words)


def split_sentence(sentence: str) -> list:
    return re.split(r'\s+', sentence.strip())
