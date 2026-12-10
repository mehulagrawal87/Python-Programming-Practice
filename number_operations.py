"""Number operations module demonstrating conditionals, loops, and math logic."""

from __future__ import annotations


def is_even(number: int) -> bool:
    """Return True if the integer is even, False if odd."""
    return number % 2 == 0


def check_even_odd(number: int) -> str:
    """Return 'Even' or 'Odd' for a given integer."""
    return "Even" if is_even(number) else "Odd"


def is_prime(number: int) -> bool:
    """Return True if number is a prime integer, False otherwise."""
    if number < 2:
        return False
    if number == 2:
        return True
    if number % 2 == 0:
        return False

    # Only check odd divisors up to sqrt(number) to avoid redundant work.
    limit = int(number ** 0.5) + 1
    for divisor in range(3, limit, 2):
        if number % divisor == 0:
            return False
    return True


def is_palindrome_number(number: int) -> bool:
    """Return True if a non-negative integer reads the same forward and backward."""
    if number < 0:
        return False

    original = number
    reversed_num = 0
    while number > 0:
        last_digit = number % 10
        reversed_num = reversed_num * 10 + last_digit
        number //= 10

    return original == reversed_num


def generate_fibonacci(terms: int) -> list[int]:
    """Generate a Fibonacci series with the given positive number of terms."""
    if terms <= 0:
        raise ValueError("Number of terms must be a positive integer.")

    series: list[int] = []
    first, second = 0, 1
    for _ in range(terms):
        series.append(first)
        first, second = second, first + second
    return series


def calculate_factorial(number: int) -> int:
    """Calculate the factorial of a non-negative integer iteratively."""
    if number < 0:
        raise ValueError("Factorial is not defined for negative numbers.")

    result = 1
    for i in range(2, number + 1):
        result *= i
    return result


def is_armstrong_number(number: int) -> bool:
    """Return True if number equals the sum of its digits raised to digit count."""
    if number < 0:
        return False

    digits = str(number)
    num_digits = len(digits)
    armstrong_sum = sum(int(digit) ** num_digits for digit in digits)
    return armstrong_sum == number


def find_armstrong_numbers(start: int, end: int) -> list[int]:
    """Return all Armstrong numbers within the inclusive range [start, end]."""
    if start > end:
        raise ValueError("Start value must be less than or equal to end value.")

    effective_start = max(0, start)
    return [
        num
        for num in range(effective_start, end + 1)
        if is_armstrong_number(num)
    ]


if __name__ == "__main__":
    print("Number operations quick demo:")
    print("7 is", check_even_odd(7))
    print("17 is prime:", is_prime(17))
    print("121 is palindrome:", is_palindrome_number(121))
    print("Fibonacci (7 terms):", generate_fibonacci(7))
    print("5! =", calculate_factorial(5))
    print("Armstrong numbers 1..500:", find_armstrong_numbers(1, 500))
