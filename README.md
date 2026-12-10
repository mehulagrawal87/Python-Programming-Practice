# Python Programming Practice Toolkit

A clean, beginner-friendly, menu-driven console application built with **Python 3** and the **Python Standard Library only**. Designed to demonstrate core programming fundamentals, data structures, classic searching and sorting algorithms, recursion, and safe file handling in a modular, easy-to-read codebase.

---

## Project Objectives

- Practice foundational Python syntax, control flow, loops, functions, and error handling.
- Separate business logic into dedicated, reusable modules imported by a central console interface (`main.py`).
- Build confidence implementing classic algorithms (Linear Search, Binary Search, Bubble Sort, Selection Sort, Insertion Sort) from scratch without external packages.
- Handle invalid user inputs, edge cases (such as division by zero or unsorted binary search inputs), and missing files gracefully with `try-except` blocks.

---

## Features

1. **Calculator (`calculator.py`)**
   - Addition (`+`), Subtraction (`-`), Multiplication (`*`), Division (`/`), and Modulus (`%`)
   - Graceful handling of division/modulus by zero

2. **Number Operations (`number_operations.py`)**
   - Even or Odd checker
   - Prime number checker (optimized up to $\sqrt{n}$)
   - Palindrome number checker using digit reversal
   - Iterative Fibonacci series generator
   - Iterative factorial calculator
   - Armstrong number checker and range finder

3. **String Operations (`string_operations.py`)**
   - String reversal via slicing
   - Case-insensitive palindrome string checker (with phrase/space-ignored comparison)
   - Vowel and consonant counter
   - Word and character counter (with and without whitespace)
   - Uppercase and lowercase conversion

4. **List and Dictionary Operations (`list_operations.py`)**
   - Create and display lists (supports comma- or space-separated numbers or words)
   - Find maximum and minimum values using loops
   - Remove duplicate elements while preserving original order
   - Sort lists in ascending or descending order
   - Search for all occurrences of an element in a list
   - Interactive dictionary operations: view keys/values/items, add/update entries, look up values, and delete keys

5. **Searching Algorithms (`searching_sorting.py`)**
   - Linear Search (works on any list)
   - Binary Search (automatically sorts a copy if the entered list is unsorted, while explaining the precondition)

6. **Sorting Algorithms (`searching_sorting.py`)**
   - Bubble Sort (with early-exit optimization)
   - Selection Sort
   - Insertion Sort
   - Side-by-side comparison of all three sorting algorithms

7. **Functions and Recursion (`recursion_examples.py`)**
   - Recursive factorial with base case and recursion-depth guard
   - Recursive Fibonacci sequence with safe bounds
   - Reusable function demonstrations: default parameters, keyword arguments, multiple return values (tuple unpacking), variable-length `*args`, and mixed data types (`int`, `float`, `str`, `bool`, `dict`)

8. **File Handling (`file_handling.py`)**
   - Create a text file (with overwrite confirmation if it already exists)
   - Write text to a file
   - Read file contents
   - Append new lines/information to an existing file
   - Graceful handling of missing files (`FileNotFoundError`) and directory/path errors

---

## Python Concepts Used

- **Variables & Data Types:** `int`, `float`, `str`, `bool`, `list`, `tuple`, `dict`, `set`
- **Operators:** Arithmetic (`+`, `-`, `*`, `/`, `//`, `%`, `**`), comparison, and membership (`in`)
- **Control Flow:** `if / elif / else`, `for` loops, `while` loops, `break`, `continue`
- **Functions:** Parameters, default values, keyword arguments, `*args`, type hints, docstrings, and recursion
- **Modular Programming:** Splitting responsibilities across cleanly separated `.py` modules
- **Exception Handling:** `try / except` for `ValueError`, `KeyError`, `FileNotFoundError`, `FileExistsError`, `IsADirectoryError`, `KeyboardInterrupt`, and `EOFError`
- **Standard Library Only:** Uses `pathlib` and `typing`—zero third-party dependencies

---

## Project Folder Structure

```text
Python-Programming-Practice/
├── main.py                  # Console menu interface and input validation helpers
├── calculator.py            # Basic arithmetic operations
├── number_operations.py     # Even/odd, prime, palindrome, Fibonacci, factorial, Armstrong
├── string_operations.py     # String reversal, palindrome, vowel/consonant & word counts, case
├── list_operations.py       # List utilities and dictionary CRUD operations
├── searching_sorting.py     # Linear search, binary search, bubble/selection/insertion sort
├── recursion_examples.py    # Recursive algorithms and function parameter/return demos
├── file_handling.py         # Safe text file create, write, read, append operations
├── README.md                # Project documentation
└── .gitignore               # Git ignore rules for Python cache and editor files
```

---

## Installation Instructions

1. **Ensure Python 3 is installed** (Python 3.10 or higher recommended):
   ```bash
   python --version
   ```
   *(On some systems, use `python3 --version`.)*

2. **Clone or download the repository:**
   ```bash
   git clone https://github.com/lakshya0052005/Python-Programming-Practice.git
   cd Python-Programming-Practice
   ```

3. **No external packages required**—the toolkit uses built-in Python libraries only.

---

## How to Execute the Application

Run the main menu from the project root directory:

```bash
python main.py
```

*(Or `python3 main.py` on macOS/Linux if `python` points to Python 2.)*

You can also run any individual module directly to see its built-in quick demonstration:

```bash
python calculator.py
python searching_sorting.py
```

---

## Sample Input and Output

```text
===== PYTHON PROGRAMMING TOOLKIT =====

1. Calculator
2. Number Operations
3. String Operations
4. List and Dictionary Operations
5. Searching Algorithms
6. Sorting Algorithms
7. Functions and Recursion
8. File Handling
9. Exit

Enter your choice (1-9): 2

--- Number Operations ---
1. Check Even or Odd
2. Check Prime Number
3. Check Palindrome Number
4. Generate Fibonacci Series
5. Calculate Factorial
6. Check Armstrong Number
7. Find Armstrong Numbers in Range
8. Back to Main Menu

Enter your choice (1-8): 7
Enter start of range: 1
Enter end of range: 500
Armstrong numbers between 1 and 500: [1, 2, 3, 4, 5, 6, 7, 8, 9, 153, 370, 371, 407]
```

### Example: Handling Invalid Input & Missing Files

```text
--- Calculator ---
1. Addition
...
Enter your choice (1-6): 4
Enter first number: 10
Enter second number: 0
Error: Cannot divide by zero.

--- File Handling ---
Enter your choice (1-5): 3
Enter file name or path to read: missing_notes.txt
Missing file handled gracefully: File 'missing_notes.txt' was not found.
```

---

## Example Program Explanations

### 1. Binary Search (`searching_sorting.py`)
Binary search narrows the search interval in half on every iteration by comparing the target to the middle element (`mid = (low + high) // 2`). Because it discards half of the remaining items each step, it runs in $O(\log n)$ time instead of Linear Search's $O(n)$ time—provided the input list is already sorted in ascending order.

### 2. Armstrong Number Check (`number_operations.py`)
An $n$-digit number is an Armstrong (narcissistic) number if the sum of its digits each raised to the power $n$ equals the original number. For example:
$$153 = 1^3 + 5^3 + 3^3 = 1 + 125 + 27$$
The function converts the number to a string to count its digits cleanly, sums `int(digit) ** num_digits`, and compares the total to the original number.

### 3. Recursive Factorial (`recursion_examples.py`)
`factorial_recursive(n)` demonstrates the two essentials of recursion:
- **Base case:** `if n <= 1: return 1` stops the recursion.
- **Recursive case:** `return n * factorial_recursive(n - 1)` reduces the problem size by 1 on every call.

---

## Future Improvements

- Add unit tests using Python's built-in `unittest` module.
- Add memoization (`functools.lru_cache`) comparison for recursive Fibonacci to illustrate dynamic programming.
- Add step-by-step trace visualization mode for Bubble, Selection, and Insertion Sort.
- Export session logs or calculation history to a text/CSV file.
