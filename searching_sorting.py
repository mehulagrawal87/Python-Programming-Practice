"""Searching and sorting algorithms module with step-by-step beginner logic."""

from __future__ import annotations

from typing import Any


def is_sorted(items: list[Any]) -> bool:
    """Return True if the list is sorted in ascending order."""
    return all(items[i] <= items[i + 1] for i in range(len(items) - 1))


def linear_search(items: list[Any], target: Any) -> int:
    """Search for target sequentially; return its first index or -1 if absent."""
    for index, value in enumerate(items):
        if value == target:
            return index
    return -1


def binary_search(sorted_items: list[Any], target: Any) -> int:
    """Search a sorted list using binary search; return index or -1 if absent.

    Raises ValueError if sorted_items is not in ascending order.
    """
    if not is_sorted(sorted_items):
        raise ValueError("Binary search requires a list sorted in ascending order.")

    low = 0
    high = len(sorted_items) - 1

    while low <= high:
        mid = (low + high) // 2
        guess = sorted_items[mid]
        if guess == target:
            return mid
        if guess < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1


def bubble_sort(items: list[Any]) -> list[Any]:
    """Return a new list sorted in ascending order using Bubble Sort."""
    arr = list(items)
    n = len(arr)

    for i in range(n):
        swapped = False
        # After each pass, the largest unsorted element settles at index n - 1 - i.
        for j in range(0, n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break

    return arr


def selection_sort(items: list[Any]) -> list[Any]:
    """Return a new list sorted in ascending order using Selection Sort."""
    arr = list(items)
    n = len(arr)

    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j
        if min_index != i:
            arr[i], arr[min_index] = arr[min_index], arr[i]

    return arr


def insertion_sort(items: list[Any]) -> list[Any]:
    """Return a new list sorted in ascending order using Insertion Sort."""
    arr = list(items)

    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key

    return arr


if __name__ == "__main__":
    data = [64, 34, 25, 12, 22, 11, 90]
    print("Original:", data)
    print("Bubble Sort:", bubble_sort(data))
    print("Selection Sort:", selection_sort(data))
    print("Insertion Sort:", insertion_sort(data))
    sorted_data = insertion_sort(data)
    print("Linear Search for 25:", linear_search(data, 25))
    print("Binary Search for 25:", binary_search(sorted_data, 25))
