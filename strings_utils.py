def is_palindrome(text):
    normalized = "".join(ch.lower() for ch in text if ch.isalnum())
    return normalized == normalized[::-1]


def reverse_words(text):
    return " ".join(reversed(text.split()))
