"""Functions and recursion examples module."""

from __future__ import annotations

MAX_RECURSIVE_FACTORIAL = 900
MAX_RECURSIVE_FIBONACCI = 35


def _validate_non_negative_int(value: int, name: str) -> None:
    """Validate that value is an integer >= 0 (excluding booleans)."""
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{name} must be an integer.")
    if value < 0:
        raise ValueError(f"{name} cannot be negative.")


def factorial_recursive(n: int) -> int:
    """Calculate n! recursively using base case n <= 1."""
    _validate_non_negative_int(n, "n")
    if n > MAX_RECURSIVE_FACTORIAL:
        raise ValueError(
            f"Input must be <= {MAX_RECURSIVE_FACTORIAL} to avoid exceeding Python's recursion limit."
        )

    if n <= 1:
        return 1
    return n * factorial_recursive(n - 1)


def fibonacci_recursive(n: int) -> int:
    """Return the n-th Fibonacci number (0-indexed) using recursion."""
    _validate_non_negative_int(n, "n")
    if n > MAX_RECURSIVE_FIBONACCI:
        raise ValueError(
            f"Index must be <= {MAX_RECURSIVE_FIBONACCI} for unmemoized recursive Fibonacci."
        )

    if n <= 1:
        return n
    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)


def fibonacci_series_recursive(terms: int) -> list[int]:
    """Generate a Fibonacci series of length `terms` using recursive calls."""
    if isinstance(terms, bool) or not isinstance(terms, int):
        raise TypeError("Number of terms must be an integer.")
    if terms <= 0:
        raise ValueError("Number of terms must be a positive integer.")
    if terms > MAX_RECURSIVE_FIBONACCI:
        raise ValueError(
            f"Terms must be <= {MAX_RECURSIVE_FIBONACCI} for unmemoized recursion."
        )

    return [fibonacci_recursive(i) for i in range(terms)]


def calculate_rectangle_metrics(length: float, width: float = 1.0) -> tuple[float, float]:
    """Demonstrate default parameter values and returning multiple values (area, perimeter)."""
    if length <= 0 or width <= 0:
        raise ValueError("Length and width must both be positive numbers.")
    area = length * width
    perimeter = 2 * (length + width)
    return area, perimeter


def format_student_profile(
    name: str,
    age: int,
    language: str = "Python",
    active: bool = True,
) -> dict[str, str | int | bool]:
    """Demonstrate positional, keyword, and default arguments with mixed data types."""
    cleaned_name = name.strip()
    if not cleaned_name:
        raise ValueError("Name cannot be empty.")
    if age <= 0:
        raise ValueError("Age must be a positive integer.")

    return {
        "name": cleaned_name,
        "age": age,
        "language": language.strip() or "Python",
        "active": active,
    }


def summarize_numbers(*numbers: float) -> dict[str, float | int]:
    """Demonstrate variable-length arguments (*args) and dictionary return values."""
    if not numbers:
        raise ValueError("Provide at least one number to summarize.")

    total = sum(numbers)
    count = len(numbers)
    return {
        "count": count,
        "total": total,
        "average": total / count,
        "minimum": min(numbers),
        "maximum": max(numbers),
    }


if __name__ == "__main__":
    print("5! (recursive):", factorial_recursive(5))
    print("Fibonacci series (7 terms):", fibonacci_series_recursive(7))
    print("Rectangle (5 x default 1):", calculate_rectangle_metrics(5))
    print("Profile:", format_student_profile("Riya", age=21, language="Python 3"))
    print("Summary:", summarize_numbers(10, 20, 30, 40))
