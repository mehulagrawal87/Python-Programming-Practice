"""List and dictionary operations module demonstrating Python data structures."""

from __future__ import annotations

from typing import Any


def parse_number(token: str) -> int | float:
    """Parse a numeric string as int when whole, otherwise finite float."""
    cleaned = token.strip()
    if not cleaned:
        raise ValueError("Empty value is not a number.")

    # Try integer first so values like '10' stay int instead of '10.0'.
    try:
        return int(cleaned)
    except ValueError:
        value = float(cleaned)
        if value != value or value in (float("inf"), float("-inf")):
            raise ValueError(f"Unsupported non-finite float: {token}")
        return value


def parse_list_input(raw_text: str) -> list[Any]:
    """Convert comma- or space-separated input into a list of numbers or strings.

    If every token is a valid number, returns numeric values; otherwise keeps
    all tokens as strings so list sorting and comparisons stay type-consistent.
    """
    stripped = raw_text.strip()
    if not stripped:
        raise ValueError("Input cannot be empty.")

    tokens = (
        [part.strip() for part in stripped.split(",")]
        if "," in stripped
        else stripped.split()
    )
    tokens = [token for token in tokens if token]
    if not tokens:
        raise ValueError("Please provide at least one item.")

    try:
        return [parse_number(token) for token in tokens]
    except ValueError:
        return tokens


def parse_target_for_list(raw_target: str, items: list[Any]) -> Any:
    """Parse a search target to match the element type of an existing list."""
    cleaned = raw_target.strip()
    if not cleaned:
        raise ValueError("Search value cannot be empty.")

    is_numeric_list = bool(items) and all(
        isinstance(item, (int, float)) and not isinstance(item, bool)
        for item in items
    )
    if is_numeric_list:
        return parse_number(cleaned)
    return cleaned


def create_list(items: list[Any]) -> list[Any]:
    """Return a fresh copy of the given list."""
    return list(items)


def display_list(items: list[Any]) -> str:
    """Return a readable representation of a list."""
    if not items:
        return "[] (empty list)"
    return repr(items)


def find_max_min(items: list[Any]) -> tuple[Any, Any]:
    """Find and return (maximum, minimum) values in a non-empty list using a loop."""
    if not items:
        raise ValueError("Cannot find maximum and minimum of an empty list.")

    maximum = items[0]
    minimum = items[0]
    for item in items[1:]:
        if item > maximum:
            maximum = item
        if item < minimum:
            minimum = item
    return maximum, minimum


def remove_duplicates(items: list[Any]) -> list[Any]:
    """Return a new list with duplicate items removed while preserving order."""
    unique_items: list[Any] = []
    for item in items:
        if item not in unique_items:
            unique_items.append(item)
    return unique_items


def sort_list(items: list[Any], descending: bool = False) -> list[Any]:
    """Return a new sorted copy of the list."""
    return sorted(items, reverse=descending)


def search_element(items: list[Any], target: Any) -> list[int]:
    """Return all zero-based indices where target appears in the list."""
    return [index for index, value in enumerate(items) if value == target]


def add_or_update_entry(data: dict[str, Any], key: str, value: Any) -> dict[str, Any]:
    """Add a new key-value pair or update an existing key in the dictionary."""
    cleaned_key = key.strip()
    if not cleaned_key:
        raise ValueError("Dictionary key cannot be empty.")
    data[cleaned_key] = value
    return data


def get_entry(data: dict[str, Any], key: str) -> Any:
    """Retrieve the value for a key. Raises KeyError if the key is missing."""
    cleaned_key = key.strip()
    if cleaned_key not in data:
        raise KeyError(f"Key '{cleaned_key}' was not found in the dictionary.")
    return data[cleaned_key]


def delete_entry(data: dict[str, Any], key: str) -> Any:
    """Remove a key from the dictionary and return its removed value."""
    cleaned_key = key.strip()
    if cleaned_key not in data:
        raise KeyError(f"Key '{cleaned_key}' was not found in the dictionary.")
    return data.pop(cleaned_key)


def get_dictionary_summary(data: dict[str, Any]) -> dict[str, list[Any]]:
    """Return lists of keys, values, and items from a dictionary."""
    return {
        "keys": list(data.keys()),
        "values": list(data.values()),
        "items": list(data.items()),
    }


if __name__ == "__main__":
    sample_list = [4, 2, 7, 2, 9, 4]
    print("List:", display_list(sample_list))
    print("Max/Min:", find_max_min(sample_list))
    print("Unique:", remove_duplicates(sample_list))
    print("Sorted:", sort_list(sample_list))
    print("Indices of 2:", search_element(sample_list, 2))

    sample_dict: dict[str, Any] = {"name": "Asha", "role": "Learner"}
    add_or_update_entry(sample_dict, "language", "Python")
    print("Dictionary summary:", get_dictionary_summary(sample_dict))
