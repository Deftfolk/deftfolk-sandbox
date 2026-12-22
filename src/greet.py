"""Tiny module used by Deftfolk spikes."""


def greet(name):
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
