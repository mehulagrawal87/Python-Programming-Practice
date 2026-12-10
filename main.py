"""Main entry point for the Python Programming Practice Toolkit."""

from __future__ import annotations

from typing import Any, Callable

import calculator
import file_handling
import list_operations
import number_operations
import recursion_examples
import searching_sorting
import string_operations


# ---------------------------------------------------------------------------
# Reusable console input & menu helpers
# ---------------------------------------------------------------------------


def prompt_text(prompt: str, allow_empty: bool = False) -> str:
    """Prompt the user for text input, optionally disallowing empty strings."""
    while True:
        value = input(prompt)
        if allow_empty or value.strip():
            return value
        print("Input cannot be empty. Please try again.")


def prompt_int(
    prompt: str,
    min_value: int | None = None,
    max_value: int | None = None,
) -> int:
    """Prompt until the user provides a valid integer within optional bounds."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("Invalid input. Please enter a whole number (integer).")
            continue

        if min_value is not None and value < min_value:
            print(f"Please enter an integer greater than or equal to {min_value}.")
            continue
        if max_value is not None and value > max_value:
            print(f"Please enter an integer less than or equal to {max_value}.")
            continue
        return value


def prompt_number(prompt: str) -> int | float:
    """Prompt until the user provides a valid integer or floating-point number."""
    while True:
        raw = input(prompt).strip()
        try:
            return list_operations.parse_number(raw)
        except ValueError:
            print("Invalid input. Please enter a valid number (e.g., 10 or 3.5).")


def prompt_list(prompt: str = "Enter items (comma or space separated): ") -> list[Any]:
    """Prompt until the user enters a non-empty list of items."""
    while True:
        raw = input(prompt)
        try:
            return list_operations.parse_list_input(raw)
        except ValueError as exc:
            print(f"Invalid list: {exc}")


def prompt_yes_no(prompt: str) -> bool:
    """Prompt for a yes/no response and return True for yes, False for no."""
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("Please enter 'y' (yes) or 'n' (no).")


def run_menu(
    title: str,
    options: list[tuple[str, Callable[[], None]]],
    exit_label: str = "Back to Main Menu",
    banner_style: str = "sub",
) -> None:
    """Display a numbered menu loop and dispatch selected actions safely."""
    exit_choice = str(len(options) + 1)

    while True:
        if banner_style == "main":
            print(f"\n===== {title} =====\n")
        else:
            print(f"\n--- {title} ---")

        for index, (label, _) in enumerate(options, start=1):
            print(f"{index}. {label}")
        print(f"{exit_choice}. {exit_label}")

        choice = input(f"\nEnter your choice (1-{exit_choice}): ").strip()
        if choice == exit_choice:
            break

        if choice.isdigit():
            selected_idx = int(choice) - 1
            if 0 <= selected_idx < len(options):
                _, action = options[selected_idx]
                try:
                    action()
                except Exception as exc:
                    print(f"Error: {exc}")
                continue

        print(f"Invalid choice. Please select a number between 1 and {exit_choice}.")


# ---------------------------------------------------------------------------
# 1. Calculator menu
# ---------------------------------------------------------------------------


def _run_calculator_operation(op_key: str) -> None:
    """Prompt for two operands and execute the chosen calculator operation."""
    first = prompt_number("Enter first number: ")
    second = prompt_number("Enter second number: ")
    name, symbol, result = calculator.calculate(op_key, first, second)
    print(f"Result ({name}): {first} {symbol} {second} = {result}")


def calculator_menu() -> None:
    """Interactive menu for basic arithmetic calculator operations."""
    options = [
        (name, lambda key=key: _run_calculator_operation(key))
        for key, (name, _, _) in calculator.OPERATIONS.items()
    ]
    run_menu("Calculator", options)


# ---------------------------------------------------------------------------
# 2. Number operations menu
# ---------------------------------------------------------------------------


def _handle_even_odd() -> None:
    number = prompt_int("Enter an integer: ")
    print(f"{number} is {number_operations.check_even_odd(number)}.")


def _handle_prime() -> None:
    number = prompt_int("Enter an integer: ")
    status = "a prime number" if number_operations.is_prime(number) else "not a prime number"
    print(f"{number} is {status}.")


def _handle_palindrome_number() -> None:
    number = prompt_int("Enter an integer: ")
    status = "a palindrome" if number_operations.is_palindrome_number(number) else "not a palindrome"
    print(f"{number} is {status}.")


def _handle_fibonacci_series() -> None:
    terms = prompt_int("Enter number of terms (positive integer): ", min_value=1, max_value=1000)
    series = number_operations.generate_fibonacci(terms)
    print(f"Fibonacci series ({terms} terms): {series}")


def _handle_factorial() -> None:
    number = prompt_int("Enter a non-negative integer: ", min_value=0, max_value=1000)
    result = number_operations.calculate_factorial(number)
    print(f"{number}! = {result}")


def _handle_armstrong_check() -> None:
    number = prompt_int("Enter an integer: ")
    status = "an Armstrong number" if number_operations.is_armstrong_number(number) else "not an Armstrong number"
    print(f"{number} is {status}.")


def _handle_armstrong_range() -> None:
    start = prompt_int("Enter start of range: ")
    end = prompt_int("Enter end of range: ")
    if end - max(0, start) > 100000:
        print("Range too large. Please keep range span within 100,000 numbers.")
        return
    results = number_operations.find_armstrong_numbers(start, end)
    print(f"Armstrong numbers between {start} and {end}: {results}")


def number_operations_menu() -> None:
    """Interactive menu for number theory and loop-based exercises."""
    options = [
        ("Check Even or Odd", _handle_even_odd),
        ("Check Prime Number", _handle_prime),
        ("Check Palindrome Number", _handle_palindrome_number),
        ("Generate Fibonacci Series", _handle_fibonacci_series),
        ("Calculate Factorial", _handle_factorial),
        ("Check Armstrong Number", _handle_armstrong_check),
        ("Find Armstrong Numbers in Range", _handle_armstrong_range),
    ]
    run_menu("Number Operations", options)


# ---------------------------------------------------------------------------
# 3. String operations menu
# ---------------------------------------------------------------------------


def _handle_reverse_string() -> None:
    text = prompt_text("Enter text to reverse: ")
    print(f"Reversed text: {string_operations.reverse_string(text)}")


def _handle_palindrome_string() -> None:
    text = prompt_text("Enter text to check: ")
    exact_match = string_operations.is_palindrome_string(text, ignore_spaces=False)
    print(
        f"'{text}' is {'a palindrome' if exact_match else 'not a palindrome'} (case-insensitive)."
    )
    if any(ch.isspace() for ch in text):
        phrase_match = string_operations.is_palindrome_string(text, ignore_spaces=True)
        print(
            f"Ignoring spaces: '{text}' is {'a palindrome' if phrase_match else 'not a palindrome'}."
        )


def _handle_vowels_consonants() -> None:
    text = prompt_text("Enter text to analyze: ")
    vowels, consonants = string_operations.count_vowels_and_consonants(text)
    print(f"Vowels: {vowels}, Consonants: {consonants}")


def _handle_words_characters() -> None:
    text = prompt_text("Enter text to count: ")
    counts = string_operations.count_words_and_characters(text)
    print(
        f"Words: {counts['words']} | "
        f"Characters (with spaces): {counts['characters_with_spaces']} | "
        f"Characters (without spaces): {counts['characters_without_spaces']}"
    )


def _handle_case_conversion() -> None:
    text = prompt_text("Enter text to convert: ")
    upper_text, lower_text = string_operations.convert_case(text)
    print(f"Uppercase: {upper_text}")
    print(f"Lowercase: {lower_text}")


def string_operations_menu() -> None:
    """Interactive menu for string manipulation and text analysis."""
    options = [
        ("Reverse a String", _handle_reverse_string),
        ("Check Palindrome String", _handle_palindrome_string),
        ("Count Vowels and Consonants", _handle_vowels_consonants),
        ("Count Words and Characters", _handle_words_characters),
        ("Convert to Uppercase and Lowercase", _handle_case_conversion),
    ]
    run_menu("String Operations", options)


# ---------------------------------------------------------------------------
# 4. List and dictionary operations menu
# ---------------------------------------------------------------------------


def list_dictionary_menu() -> None:
    """Interactive menu for Python list and dictionary operations."""
    working_list: list[Any] = []
    working_dict: dict[str, Any] = {
        "name": "Alex",
        "language": "Python",
        "level": "Beginner",
    }

    def ensure_list() -> list[Any]:
        if not working_list:
            print("Current list is empty. Let's create one first.")
            working_list[:] = prompt_list()
            print(f"List created: {list_operations.display_list(working_list)}")
        return working_list

    def create_or_replace() -> None:
        working_list[:] = prompt_list()
        print(f"List saved: {list_operations.display_list(working_list)}")

    def show_list() -> None:
        print(f"Current list: {list_operations.display_list(working_list)}")

    def show_max_min() -> None:
        items = ensure_list()
        maximum, minimum = list_operations.find_max_min(items)
        print(f"List: {items}")
        print(f"Maximum: {maximum} | Minimum: {minimum}")

    def show_unique() -> None:
        items = ensure_list()
        unique = list_operations.remove_duplicates(items)
        print(f"Original: {items}")
        print(f"Without duplicates: {unique}")

    def show_sorted() -> None:
        items = ensure_list()
        descending = prompt_yes_no("Sort in descending order? (y/n): ")
        sorted_items = list_operations.sort_list(items, descending=descending)
        order = "descending" if descending else "ascending"
        print(f"Original: {items}")
        print(f"Sorted ({order}): {sorted_items}")

    def search_in_list() -> None:
        items = ensure_list()
        raw_target = prompt_text("Enter element to search for: ")
        target = list_operations.parse_target_for_list(raw_target, items)
        indices = list_operations.search_element(items, target)
        if indices:
            print(f"Element {target!r} found at index/indices: {indices}")
        else:
            print(f"Element {target!r} was not found in {items}.")

    def dictionary_submenu() -> None:
        def view_dict() -> None:
            summary = list_operations.get_dictionary_summary(working_dict)
            print(f"Dictionary: {working_dict}")
            print(f"Keys: {summary['keys']}")
            print(f"Values: {summary['values']}")
            print(f"Items: {summary['items']}")

        def add_update_dict() -> None:
            key = prompt_text("Enter key: ").strip()
            value = prompt_text("Enter value: ", allow_empty=True).strip()
            list_operations.add_or_update_entry(working_dict, key, value)
            print(f"Saved '{key}': '{value}'. Updated dictionary: {working_dict}")

        def lookup_dict() -> None:
            key = prompt_text("Enter key to look up: ")
            value = list_operations.get_entry(working_dict, key)
            print(f"Value for '{key.strip()}': {value}")

        def delete_dict() -> None:
            key = prompt_text("Enter key to delete: ")
            removed = list_operations.delete_entry(working_dict, key)
            print(f"Removed '{key.strip()}' (value was {removed!r}). Dictionary: {working_dict}")

        dict_options = [
            ("Display Dictionary (Keys, Values, Items)", view_dict),
            ("Add or Update Key-Value Pair", add_update_dict),
            ("Look Up Value by Key", lookup_dict),
            ("Delete a Key", delete_dict),
        ]
        run_menu("Dictionary Operations", dict_options, exit_label="Back to List & Dictionary Menu")

    options = [
        ("Create / Replace List", create_or_replace),
        ("Display Current List", show_list),
        ("Find Maximum and Minimum Values", show_max_min),
        ("Remove Duplicate Elements", show_unique),
        ("Sort List", show_sorted),
        ("Search for an Element", search_in_list),
        ("Dictionary Operations", dictionary_submenu),
    ]
    run_menu("List and Dictionary Operations", options)


# ---------------------------------------------------------------------------
# 5. Searching algorithms menu
# ---------------------------------------------------------------------------


def _handle_linear_search() -> None:
    items = prompt_list()
    raw_target = prompt_text("Enter target element to search: ")
    target = list_operations.parse_target_for_list(raw_target, items)
    index = searching_sorting.linear_search(items, target)
    if index != -1:
        print(f"Linear Search: {target!r} found at index {index}.")
    else:
        print(f"Linear Search: {target!r} was not found.")


def _handle_binary_search() -> None:
    items = prompt_list()
    working = items
    if not searching_sorting.is_sorted(items):
        working = searching_sorting.insertion_sort(items)
        print(f"Note: Binary Search requires a sorted list. Sorted list: {working}")

    raw_target = prompt_text("Enter target element to search: ")
    target = list_operations.parse_target_for_list(raw_target, working)
    index = searching_sorting.binary_search(working, target)
    if index != -1:
        print(f"Binary Search: {target!r} found at index {index} in {working}.")
    else:
        print(f"Binary Search: {target!r} was not found in {working}.")


def searching_menu() -> None:
    """Interactive menu for searching algorithms."""
    options = [
        ("Linear Search", _handle_linear_search),
        ("Binary Search", _handle_binary_search),
    ]
    run_menu("Searching Algorithms", options)


# ---------------------------------------------------------------------------
# 6. Sorting algorithms menu
# ---------------------------------------------------------------------------


def _run_sort_algorithm(name: str, sorter: Callable[[list[Any]], list[Any]]) -> None:
    items = prompt_list()
    sorted_items = sorter(items)
    print(f"Original list: {items}")
    print(f"{name} result: {sorted_items}")


def _compare_all_sorts() -> None:
    items = prompt_list()
    print(f"Original list:  {items}")
    print(f"Bubble Sort:    {searching_sorting.bubble_sort(items)}")
    print(f"Selection Sort: {searching_sorting.selection_sort(items)}")
    print(f"Insertion Sort: {searching_sorting.insertion_sort(items)}")


def sorting_menu() -> None:
    """Interactive menu for sorting algorithms."""
    options = [
        ("Bubble Sort", lambda: _run_sort_algorithm("Bubble Sort", searching_sorting.bubble_sort)),
        ("Selection Sort", lambda: _run_sort_algorithm("Selection Sort", searching_sorting.selection_sort)),
        ("Insertion Sort", lambda: _run_sort_algorithm("Insertion Sort", searching_sorting.insertion_sort)),
        ("Compare All Three Sorting Algorithms", _compare_all_sorts),
    ]
    run_menu("Sorting Algorithms", options)


# ---------------------------------------------------------------------------
# 7. Functions and recursion menu
# ---------------------------------------------------------------------------


def _handle_recursive_factorial() -> None:
    n = prompt_int(
        f"Enter a non-negative integer (0-{recursion_examples.MAX_RECURSIVE_FACTORIAL}): ",
        min_value=0,
        max_value=recursion_examples.MAX_RECURSIVE_FACTORIAL,
    )
    print(f"Recursive {n}! = {recursion_examples.factorial_recursive(n)}")


def _handle_recursive_fibonacci() -> None:
    terms = prompt_int(
        f"Enter number of terms (1-{recursion_examples.MAX_RECURSIVE_FIBONACCI}): ",
        min_value=1,
        max_value=recursion_examples.MAX_RECURSIVE_FIBONACCI,
    )
    series = recursion_examples.fibonacci_series_recursive(terms)
    print(f"Recursive Fibonacci series ({terms} terms): {series}")


def _handle_rectangle_demo() -> None:
    length = prompt_number("Enter rectangle length (> 0): ")
    use_default = prompt_yes_no("Use default width = 1.0? (y/n): ")
    if use_default:
        area, perimeter = recursion_examples.calculate_rectangle_metrics(length)
        width_used: float = 1.0
    else:
        width = prompt_number("Enter rectangle width (> 0): ")
        area, perimeter = recursion_examples.calculate_rectangle_metrics(length, width=width)
        width_used = width
    print(f"Rectangle ({length} x {width_used}) -> Area: {area}, Perimeter: {perimeter}")


def _handle_profile_demo() -> None:
    name = prompt_text("Enter student name: ")
    age = prompt_int("Enter student age: ", min_value=1, max_value=150)
    language_input = input("Preferred language [press Enter for default 'Python']: ").strip()
    active = prompt_yes_no("Currently active learner? (y/n): ")
    if language_input:
        profile = recursion_examples.format_student_profile(
            name,
            age,
            language=language_input,
            active=active,
        )
    else:
        profile = recursion_examples.format_student_profile(
            name,
            age,
            active=active,
        )
    print(f"Generated profile dict: {profile}")


def _handle_varargs_demo() -> None:
    while True:
        raw = prompt_list("Enter numbers to summarize (comma or space separated): ")
        if all(
            isinstance(value, (int, float)) and not isinstance(value, bool)
            for value in raw
        ):
            break
        print("Invalid input. Please enter numeric values only (e.g., 10, 20, 30).")

    summary = recursion_examples.summarize_numbers(*raw)
    print(f"Summary (*args): {summary}")


def functions_recursion_menu() -> None:
    """Interactive menu for reusable functions and recursion examples."""
    options = [
        ("Factorial Using Recursion", _handle_recursive_factorial),
        ("Fibonacci Series Using Recursion", _handle_recursive_fibonacci),
        ("Demo: Default Arguments & Multiple Returns", _handle_rectangle_demo),
        ("Demo: Keyword Arguments & Data Types", _handle_profile_demo),
        ("Demo: Variable-Length Arguments (*args)", _handle_varargs_demo),
    ]
    run_menu("Functions and Recursion", options)


# ---------------------------------------------------------------------------
# 8. File handling menu
# ---------------------------------------------------------------------------


def _handle_create_file() -> None:
    filepath = prompt_text("Enter file name or path to create (e.g., notes.txt): ")
    content = prompt_text("Enter initial text (optional, press Enter to leave blank): ", allow_empty=True)
    try:
        created_path = file_handling.create_file(filepath, content, overwrite=False)
    except FileExistsError:
        if prompt_yes_no(f"File '{filepath.strip()}' already exists. Overwrite? (y/n): "):
            created_path = file_handling.create_file(filepath, content, overwrite=True)
        else:
            print("File creation cancelled.")
            return
    print(f"File created successfully: {created_path}")


def _handle_write_file() -> None:
    filepath = prompt_text("Enter file name or path to write to: ")
    content = prompt_text("Enter text to write: ", allow_empty=True)
    written = file_handling.write_file(filepath, content)
    print(f"Successfully wrote {written} character(s) to '{filepath.strip()}'.")


def _handle_read_file() -> None:
    filepath = prompt_text("Enter file name or path to read: ")
    try:
        content = file_handling.read_file(filepath)
    except FileNotFoundError as exc:
        print(f"Missing file handled gracefully: {exc}")
        return
    print(f"\n--- Contents of '{filepath.strip()}' ---")
    print(content if content else "(File is empty)")
    print("--- End of file ---")


def _handle_append_file() -> None:
    filepath = prompt_text("Enter existing file name or path to append to: ")
    new_text = prompt_text("Enter text to append: ")
    try:
        existing = file_handling.read_file(filepath)
        prefix = "\n" if existing and not existing.endswith("\n") else ""
        written = file_handling.append_to_file(filepath, prefix + new_text)
        print(f"Successfully appended {written} character(s) to '{filepath.strip()}'.")
    except FileNotFoundError as exc:
        print(f"Missing file handled gracefully: {exc}")
        if prompt_yes_no("Would you like to create this file with your text instead? (y/n): "):
            written = file_handling.append_to_file(filepath, new_text, create_if_missing=True)
            print(f"Created '{filepath.strip()}' and wrote {written} character(s).")


def file_handling_menu() -> None:
    """Interactive menu for text file operations."""
    options = [
        ("Create a Text File", _handle_create_file),
        ("Write Information into a File", _handle_write_file),
        ("Read File Contents", _handle_read_file),
        ("Append New Information", _handle_append_file),
    ]
    run_menu("File Handling", options)


# ---------------------------------------------------------------------------
# Application entry point
# ---------------------------------------------------------------------------


def main() -> None:
    """Launch the Python Programming Practice Toolkit console application."""
    main_options = [
        ("Calculator", calculator_menu),
        ("Number Operations", number_operations_menu),
        ("String Operations", string_operations_menu),
        ("List and Dictionary Operations", list_dictionary_menu),
        ("Searching Algorithms", searching_menu),
        ("Sorting Algorithms", sorting_menu),
        ("Functions and Recursion", functions_recursion_menu),
        ("File Handling", file_handling_menu),
    ]

    try:
        run_menu(
            "PYTHON PROGRAMMING TOOLKIT",
            main_options,
            exit_label="Exit",
            banner_style="main",
        )
        print("Thank you for using the Python Programming Practice Toolkit. Goodbye!")
    except (KeyboardInterrupt, EOFError):
        print("\nSession ended. Goodbye!")


if __name__ == "__main__":
    main()
