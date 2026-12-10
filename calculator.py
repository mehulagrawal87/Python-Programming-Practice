"""Calculator module providing basic arithmetic operations."""

from __future__ import annotations

from typing import Callable


def add(a: float, b: float) -> float:
    """Return the sum of two numbers."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Return the difference between two numbers (a - b)."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Return the product of two numbers."""
    return a * b


def divide(a: float, b: float) -> float:
    """Return the quotient (a / b). Raises ValueError on division by zero."""
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b


def modulus(a: float, b: float) -> float:
    """Return the remainder (a % b). Raises ValueError when divisor is zero."""
    if b == 0:
        raise ValueError("Cannot calculate modulus with zero as the divisor.")
    return a % b


OPERATIONS: dict[str, tuple[str, str, Callable[[float, float], float]]] = {
    "1": ("Addition", "+", add),
    "2": ("Subtraction", "-", subtract),
    "3": ("Multiplication", "*", multiply),
    "4": ("Division", "/", divide),
    "5": ("Modulus", "%", modulus),
}


def calculate(operation_key: str, a: float, b: float) -> tuple[str, str, float]:
    """Execute a calculator operation by key and return (name, symbol, result)."""
    if operation_key not in OPERATIONS:
        raise ValueError(f"Unsupported operation key: {operation_key}")
    name, symbol, func = OPERATIONS[operation_key]
    return name, symbol, func(a, b)


if __name__ == "__main__":
    print("Calculator quick demo:")
    print("10 + 5 =", add(10, 5))
    print("10 - 5 =", subtract(10, 5))
    print("10 * 5 =", multiply(10, 5))
    print("10 / 5 =", divide(10, 5))
    print("10 % 3 =", modulus(10, 3))
