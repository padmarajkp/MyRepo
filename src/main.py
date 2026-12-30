"""Tiny example application."""


def greet(name: str) -> str:
    """Return a friendly greeting for a name."""
    return f"Hello, {name}!"


if __name__ == "__main__":
    print(greet("world"))
