"""Tiny module used by Deftfolk spikes."""


def greet(name):
    if not name:
        raise ValueError("name must not be empty")
    return f"Hello, {name}!"


def farewell(name):
    if not name:
        raise ValueError("name must not be empty")
    return f"Goodbye, {name}!"


def shout(name):
    if not name:
        raise ValueError("name must not be empty")
    return f"HELLO, {name.upper()}!"


def whisper(name):
    stripped = name.strip()
    if not stripped:
        raise ValueError("name must not be empty")
    return f"hello, {stripped.lower()}..."


def truncate(text, width):
    """Return text shortened to width characters with a trailing ellipsis."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    if width < 4:
        raise ValueError("width must be at least 4")
    if len(text) <= width:
        return text
    return text[: width - 3] + "..."


def count_vowels(text):
    """Return the number of vowels (a, e, i, o, u, case-insensitive) in text."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    return sum(1 for char in text.lower() if char in "aeiou")


def reverse_words(text):
    """Return text with its whitespace-separated words in reverse order."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    return " ".join(reversed(text.split()))


def count_words(text):
    """Return the number of whitespace-separated words in text."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    return len(text.split())


def is_palindrome(text):
    """Return True if the letters and digits of text, lower-cased, read the
    same backwards; strings with no letters or digits count as palindromes."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    cleaned = [char for char in text.lower() if char.isalnum()]
    return cleaned == cleaned[::-1]


def title_case(text):
    """Return text with each whitespace-separated word capitalised, joined by single spaces."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    return " ".join(word.capitalize() for word in text.split())


def initials(name):
    """Return the upper-case first character of each whitespace-separated word in name."""
    if not isinstance(name, str):
        raise TypeError("name must be a string")
    return "".join(word[0].upper() for word in name.split())
