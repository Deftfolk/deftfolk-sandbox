"""Tiny module used by Deftfolk spikes."""


def greet(name):
    return f"Hello, {name}!"


def farewell(name):
    if not name:
        raise ValueError("name must not be empty")
    return f"Goodbye, {name}!"
