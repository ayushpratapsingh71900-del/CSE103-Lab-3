"""A small starter program for the CSE103 Lab 3 repository."""


def greet(name: str = "Student") -> str:
    """Return a friendly greeting."""
    return f"Hello, {name}!"


if __name__ == "__main__":
    user_name = input("Enter your name: ").strip() or "Student"
    print(greet(user_name))
