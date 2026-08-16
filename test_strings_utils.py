from strings_utils import is_palindrome, reverse_words


def test_is_palindrome_simple_word():
    assert is_palindrome("ana") is True


def test_is_palindrome_with_punctuation_and_case():
    assert is_palindrome("Anita lava la tina") is True


def test_is_palindrome_false_case():
    assert is_palindrome("hola") is False


def test_reverse_words_simple_sentence():
    assert reverse_words("hola mundo") == "mundo hola"


def test_is_palindrome_empty_string():
    assert is_palindrome("") is True


def test_reverse_words_empty_string():
    assert reverse_words("") == ""
