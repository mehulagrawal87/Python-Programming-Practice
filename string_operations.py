"""String operations module demonstrating string slicing and text analysis."""

from __future__ import annotations

VOWELS = set("aeiouAEIOU")


def reverse_string(text: str) -> str:
    """Return the reversed version of the input string."""
    return text[::-1]


def is_palindrome_string(text: str, ignore_spaces: bool = False) -> bool:
    """Check if text is a palindrome (case-insensitive).

    Returns False for empty or whitespace-only text.
    """
    if not text.strip():
        return False

    cleaned = text.lower()
    if ignore_spaces:
        cleaned = "".join(ch for ch in cleaned if not ch.isspace())

    return cleaned == cleaned[::-1]


def count_vowels_and_consonants(text: str) -> tuple[int, int]:
    """Return (vowel_count, consonant_count) for alphabetic characters in text."""
    vowels = 0
    consonants = 0
    for ch in text:
        if ch.isalpha():
            if ch in VOWELS:
                vowels += 1
            else:
                consonants += 1
    return vowels, consonants


def count_words_and_characters(text: str) -> dict[str, int]:
    """Return word count and character counts (with and without whitespace)."""
    words = len(text.split())
    characters_with_spaces = len(text)
    characters_without_spaces = sum(1 for ch in text if not ch.isspace())
    return {
        "words": words,
        "characters_with_spaces": characters_with_spaces,
        "characters_without_spaces": characters_without_spaces,
    }


def to_uppercase(text: str) -> str:
    """Return text converted to uppercase."""
    return text.upper()


def to_lowercase(text: str) -> str:
    """Return text converted to lowercase."""
    return text.lower()


def convert_case(text: str) -> tuple[str, str]:
    """Return a tuple of (uppercase_text, lowercase_text)."""
    return to_uppercase(text), to_lowercase(text)


if __name__ == "__main__":
    sample = "Python Practice"
    print("Reversed:", reverse_string(sample))
    print("'Madam' palindrome:", is_palindrome_string("Madam"))
    print("Vowels/Consonants:", count_vowels_and_consonants(sample))
    print("Word/Char counts:", count_words_and_characters(sample))
    print("Case conversion:", convert_case(sample))
